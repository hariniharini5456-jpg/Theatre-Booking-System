#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
# MovieX movie listing module
# Database: theatre | Table: movie_reg
# Run through Apache CGI, not by opening this .py file directly.

import cgitb
import html
import os
import pymysql
from pymysql.cursors import DictCursor

cgitb.enable()

print("Content-Type: text/html; charset=utf-8\r\n")

# =========================================================
# CONFIGURATION
# =========================================================
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "theatre"

# Change to "img/" if seller posters are stored in the img folder.
POSTER_FOLDER = "uploads/"
FALLBACK_POSTER = "img/no-poster.jpg"

movies = []
db_error = ""


def safe(value):
    """Escape database values before inserting them into HTML."""
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


def poster_path(value):
    """Convert a saved poster filename/path into a browser URL."""
    if not value:
        return FALLBACK_POSTER

    value = str(value).strip().replace("\\", "/")

    if value.startswith(("https://", "http://", "/")):
        return html.escape(value, quote=True)

    filename = os.path.basename(value)
    return html.escape(POSTER_FOLDER + filename, quote=True)


# =========================================================
# FETCH MOVIES FROM MYSQL
# =========================================================
try:
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4",
        cursorclass=DictCursor,
        connect_timeout=5
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    id,
                    movie_title,
                    movie_poster,
                    genre,
                    language,
                    duration,
                    release_date,
                    certificate,
                    director,
                    `cast`,
                    cast_images,
                    movie_description
                FROM movie_reg
                ORDER BY id DESC
            """)

            movies = cursor.fetchall()
    finally:
        connection.close()

except Exception as exc:
    db_error = str(exc)


# =========================================================
# PAGE HEADER AND PREMIUM RESPONSIVE DESIGN
# =========================================================
print("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MovieX | Explore Movies</title>

<link rel="stylesheet"
 href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
<link rel="stylesheet"
 href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css">

<style>
* { box-sizing: border-box; }

:root {
    --bg: #05080f;
    --panel: #101722;
    --border: #253244;
    --red: #ff2638;
    --muted: #a3afbf;
}

body {
    margin: 0;
    background: var(--bg);
    color: #fff;
    font-family: Arial, Helvetica, sans-serif;
}

a {
    text-decoration: none;
}
 .moviex-header {
        height: 70px;
        background: #020b14;
        border-bottom: 1px solid #173047;

        display: flex;
        align-items: center;
        justify-content: space-between;

        padding: 0 6%;
        position: sticky;
        top: 0;
        z-index: 1000;
      }

      .logo {
        font-size: 30px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -1px;
      }

      .logo span {
        color: #ff2638;
      }

      .nav-menu {
        display: flex;
        align-items: center;
        gap: 40px;
      }

      .nav-menu a {
        color: #ffffff;
        font-size: 15px;
        transition: 0.3s;
        position: relative;
      }

      .nav-menu a:hover {
        color: #ff2638;
      }

      .nav-menu a.active {
        color: #ff2638;
      }

      .nav-menu a.active::after {
        content: "";
        position: absolute;
        left: 0;
        bottom: -24px;

        width: 100%;
        height: 3px;

        background: #ff2638;
        border-radius: 5px;
      }

      .header-right {
        display: flex;
        align-items: center;
        gap: 18px;
      }

      .search-icon {
        width: 44px;
        height: 44px;

        border-radius: 50%;
        border: 1px solid #28445b;

        display: flex;
        align-items: center;
        justify-content: center;

        color: #ffffff;
        font-size: 18px;

        transition: 0.3s;
      }

      .search-icon:hover {
        border-color: #ff2638;
        color: #ff2638;
      }

      .profile-icon {
        width: 44px;
        height: 44px;

        border-radius: 50%;

        background: #ff2638;

        display: flex;
        align-items: center;
        justify-content: center;

        color: white;
        font-size: 19px;
      }

.page-heading {
    padding-top: 54px;
    padding-bottom: 30px;
}

.eyebrow {
    color: var(--red);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.page-heading h1 {
    font-size: clamp(34px, 5vw, 53px);
    font-weight: 900;
    letter-spacing: -1.5px;
    margin: 10px 0;
}

.subtitle {
    color: var(--muted);
    margin: 0;
    line-height: 1.7;
}

.search-box {
    width: 100%;
    max-width: 340px;
    padding: 14px 17px;
    background: #101722;
    color: #fff;
    border: 1px solid #2a3748;
    border-radius: 12px;
    outline: none;
}

.search-box:focus {
    border-color: var(--red);
    box-shadow: 0 0 0 3px rgba(255, 38, 56, .1);
}

.featured-movie {
    position: relative;
    min-height: 370px;
    display: flex;
    align-items: center;
    overflow: hidden;
    border: 1px solid #344154;
    border-radius: 22px;
    margin-bottom: 55px;
    background: linear-gradient(110deg, #172333, #080d16);
    background-size: cover;
    background-position: center;
}

.featured-content {
    position: relative;
    z-index: 1;
    padding: clamp(24px, 5vw, 48px);
    width: 100%;
    max-width: 680px;
}

.featured-content h2 {
    font-size: clamp(34px, 5vw, 58px);
    font-weight: 900;
    line-height: 1.1;
    overflow-wrap: anywhere;
    margin: 15px 0;
}

.featured-description {
    color: #c3ccd8;
    font-size: 14px;
    line-height: 1.8;
    max-width: 520px;
    margin-top: 15px;
}

.movie-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 20px 0;
}

.meta-pill {
    background: rgba(255,255,255,.09);
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 7px;
    padding: 7px 11px;
    font-size: 12px;
    color: #f0f3f8;
}

.btn-danger {
    background: var(--red);
    border-color: var(--red);
    color: white;
    font-weight: 700;
    border-radius: 9px;
    padding: 12px 21px;
    transition: .2s;
}

.btn-danger:hover {
    background: #d91c2c;
    border-color: #d91c2c;
    color: white;
    transform: translateY(-1px);
}

.section-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    margin-bottom: 25px;
}

.section-heading h2 {
    font-size: clamp(23px, 3vw, 31px);
    font-weight: 900;
    margin: 0;
}

.section-heading p {
    color: var(--muted);
    font-size: 13px;
    margin: 7px 0 0;
}

.movie-card {
    height: 100%;
    overflow: hidden;
    border: 1px solid #202c3c;
    border-radius: 16px;
    background: linear-gradient(160deg, #131d2b, #0b111b);
    transition: transform .3s, border-color .3s, box-shadow .3s;
}

.movie-card:hover {
    transform: translateY(-7px);
    border-color: rgba(255, 38, 56, .75);
    box-shadow: 0 18px 38px rgba(0,0,0,.32);
}

.poster-wrap {
    height: 310px;
    position: relative;
    overflow: hidden;
    background: #151e2b;
}

.movie-img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform .45s;
}

.movie-card:hover .movie-img {
    transform: scale(1.055);
}

.poster-overlay {
    position: absolute;
    inset: 45% 0 0;
    background: linear-gradient(transparent, rgba(0,0,0,.55));
    pointer-events: none;
}

.certificate-badge {
    position: absolute;
    top: 12px;
    left: 12px;
    background: rgba(5,8,15,.84);
    border: 1px solid rgba(255,255,255,.2);
    color: #fff;
    padding: 6px 9px;
    border-radius: 7px;
    font-size: 11px;
    font-weight: 800;
    backdrop-filter: blur(8px);
}

.movie-content {
    padding: 17px;
}

.movie-content h3 {
    font-size: 18px;
    font-weight: 800;
    line-height: 1.4;
    overflow-wrap: anywhere;
    margin: 0 0 12px;
}

.movie-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin-bottom: 13px;
}

.movie-tag {
    font-size: 11px;
    color: #c7d2e1;
    background: #1a2635;
    border-radius: 6px;
    padding: 6px 8px;
}

.movie-description {
    font-size: 12px;
    line-height: 1.7;
    color: var(--muted);
    min-height: 42px;
    margin-bottom: 16px;
    overflow-wrap: anywhere;
}

.movie-content .btn {
    width: 100%;
    padding: 11px;
    font-size: 13px;
}

.no-movies {
    background: var(--panel);
    border: 1px dashed #334155;
    border-radius: 16px;
    padding: 55px 20px;
    text-align: center;
    color: var(--muted);
}

.no-movies i {
    font-size: 40px;
    color: #64748b;
    margin-bottom: 16px;
}

.error-panel {
    background: #2a1118;
    color: #ffe1e5;
    border: 1px solid #80303c;
    border-radius: 12px;
    padding: 20px;
    overflow-wrap: anywhere;
}

.error-panel pre {
    color: #ffe1e5;
    white-space: pre-wrap;
    margin-bottom: 0;
}

.moviex-footer {
    border-top: 1px solid var(--border);
    background: #03060b;
    margin-top: 75px;
    padding: 38px 7% 22px;
}

/* ================= FOOTER ================= */

.footer {
    background: #080d18;
    padding: 50px 8% 20px;
    margin-top: 70px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.footer-container {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1.3fr;
    gap: 45px;
    max-width: 1200px;
    margin: 0 auto;
}

.footer-box {
    min-width: 0;
}

.footer span {
    color: #ff1e1e;
}

.footer-box h2 {
    color: #fff;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 18px;
}

.footer-box h3 {
    color: #fff;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 20px;
}

.footer-box p {
    color: #b8c0ce;
    font-size: 14px;
    line-height: 1.8;
    margin-bottom: 12px;
    overflow-wrap: anywhere;
}

.footer-box p i {
    color: #ff3946;
    width: 23px;
    margin-right: 5px;
}

.footer-box a {
    display: block;
    width: fit-content;
    color: #b8c0ce;
    text-decoration: none;
    margin-bottom: 13px;
    font-size: 14px;
    transition: color 0.3s ease,
                transform 0.3s ease;
}

.footer-box a:hover {
    color: #ff3946;
    transform: translateX(5px);
}

.footer-bottom {
    max-width: 1200px;
    margin: 30px auto 0;
    padding-top: 20px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    text-align: center;
}

.footer-bottom p {
    margin: 0;
    color: #929cad;
    font-size: 13px;
}

/* TABLET */
@media (max-width: 768px) {
    .footer {
        padding: 40px 6% 20px;
    }

    .footer-container {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 30px 22px;
    }

    .footer-box:first-child {
        grid-column: 1 / -1;
    }
}

/* MOBILE */
@media (max-width: 480px) {
    .footer-container {
        grid-template-columns: 1fr;
        gap: 25px;
    }

    .footer-box:first-child {
        grid-column: auto;
    }

    .footer-box h2 {
        font-size: 27px;
    }
}


/* =========================================================
   MOBILE
===========================
    .nav-menu {
        order: 3;
        width: 100%;
        justify-content: center;
        gap: 15px;
    }

    .nav-menu a {
        font-size: 12px;
    }

    .page-heading {
        padding-top: 34px;
    }

    .featured-movie {
        min-height: 320px;
    }

    .poster-wrap {
        height: 250px;
    }

    .movie-content {
        padding: 12px;
    }

    .movie-content h3 {
        font-size: 15px;
    }

    .footer-grid {
        grid-template-columns: 1fr;
        gap: 24px;
    }
}

@media (max-width: 420px) {
    .poster-wrap {
        height: 205px;
    }

    .movie-description {
        min-height: 0;
    }

    .featured-content {
        padding: 20px;
    }
}
</style>
</head>

<body>

 <header class="moviex-header">
      <a href="movie.html" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py"> Home </a>

        <a href="movie_page.py" class="active"> Movies </a>

     

        <a href="my_bookings.py"> My Bookings </a>

        <a href="contact.py"> Contact </a>
      </nav>

      

        <a href="profile.py" class="profile-icon">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>
""")

# =========================================================
# PAGE CONTENT
# =========================================================
print('<main class="container">')

if db_error:
    print("""
    <section class="py-5">
        <div class="error-panel">
            <h3>
                <i class="fa-solid fa-triangle-exclamation me-2"></i>
                Unable to load movies
            </h3>
            <p class="mb-2">
                Check the database connection, table name, and column names.
            </p>
            <pre>""")

    print(safe(db_error))

    print("""</pre>
        </div>
    </section>
    """)

else:
    print("""
    <section class="page-heading">
        <div class="row align-items-center g-3">
            <div class="col-md-7">
                <span class="eyebrow">Your next favourite film</span>
                <h1>
                    Explore Movies<span style="color:#ff2638">.</span>
                </h1>
                <p class="subtitle">
                    Discover stories, explore your favourites,
                    and find your next theatre experience.
                </p>
            </div>

            <div class="col-md-5 d-flex justify-content-md-end">
                <input type="search"
                       id="movieSearch"
                       class="search-box"
                       placeholder="Search by movie title..."
                       aria-label="Search movies">
            </div>
        </div>
    </section>
    """)

    if not movies:
        print("""
        <section class="no-movies">
            <i class="fa-solid fa-film"></i>
            <h3 class="text-white">No movies available yet</h3>
            <p>
                New movies will appear here after the seller adds them.
            </p>
        </section>
        """)

    else:
        featured = movies[0]

        featured_id = int(featured["id"])
        featured_poster = poster_path(featured.get("movie_poster"))
        featured_title = (
            safe(featured.get("movie_title")) or "Untitled Movie"
        )
        featured_genre = safe(featured.get("genre")) or "Genre TBA"
        featured_language = (
            safe(featured.get("language")) or "Language TBA"
        )
        featured_certificate = (
            safe(featured.get("certificate")) or "Certificate TBA"
        )
        featured_duration = (
            safe(featured.get("duration")) or "Duration TBA"
        )
        featured_description = (
            safe(featured.get("movie_description"))
            or "Discover this movie on MovieX."
        )

        print("""
        <section class="featured-movie"
            style="background-image:
            linear-gradient(90deg,rgba(5,8,15,.98) 0%,
            rgba(5,8,15,.86) 48%,rgba(5,8,15,.25) 100%),
            url('""" + featured_poster + """');">

            <div class="featured-content">
                <span class="eyebrow">Featured movie</span>
                <h2>""" + featured_title + """</h2>

                <div class="movie-meta">
                    <span class="meta-pill">""" + featured_genre + """</span>
                    <span class="meta-pill">""" + featured_language + """</span>
                    <span class="meta-pill">""" + featured_certificate + """</span>
                    <span class="meta-pill">""" + featured_duration + """</span>
                </div>

                <p class="featured-description">""" + featured_description + """</p>

                <a class="btn btn-danger btn-lg"
                   href="theatre.py?movie_id=""" +
                   str(featured_id) + """">
                    <i class="fa-solid fa-ticket me-2"></i>
                    Book Now
                </a>
            </div>
        </section>

        <section class="py-2">
            <div class="section-heading">
                <div>
                    <h2>Now Showing</h2>
                    <p id="movieCount">""" + str(len(movies)) + """ movies available</p>
                </div>
            </div>

            <div class="row g-3 g-md-4" id="movieGrid">
        """)

        # =================================================
        # DISPLAY ALL MOVIES FROM THE DATABASE
        # =================================================
        for movie in movies:
            movie_id = int(movie["id"])

            name = (
                safe(movie.get("movie_title")) or "Untitled Movie"
            )
            genre = safe(movie.get("genre")) or "Genre TBA"
            language = safe(movie.get("language")) or "Language TBA"
            certificate = safe(movie.get("certificate"))
            duration = safe(movie.get("duration"))

            description = (
                safe(movie.get("movie_description"))
                or "Discover this movie on MovieX."
            )

            poster = poster_path(movie.get("movie_poster"))

            print("""
            <div class="col-lg-3 col-md-4 col-6 movie-item">
                <article class="movie-card">

                    <div class="poster-wrap">
                        <img src=\"""" + poster + """\"
                             class="movie-img"
                             alt=\"""" + name + """\"
                             loading="lazy"
                             onerror="this.onerror=null;this.src='""" +
                             FALLBACK_POSTER + """';">

                        <div class="poster-overlay"></div>
            """)

            if certificate:
                print(
                    '<span class="certificate-badge">'
                    + certificate +
                    '</span>'
                )

            print("""
                    </div>

                    <div class="movie-content">
                        <h3>""" + name + """</h3>

                        <div class="movie-tags">
                            <span class="movie-tag">""" + genre + """</span>
                            <span class="movie-tag">""" + language + """</span>
            """)

            if duration:
                print(
                    '<span class="movie-tag">'
                    + duration +
                    '</span>'
                )

            print("""
                        </div>

                        <p class="movie-description">""" + description + """</p>

                        <a class="btn btn-danger"
                           href="theatre.py?movie_id=""" +
                           str(movie_id) + """">
                            <i class="fa-solid fa-ticket me-2"></i>
                            Book Now
                        </a>
                    </div>

                </article>
            </div>
            """)

        print("""
            </div>

            <p id="noSearchResults"
               class="text-center text-secondary py-5"
               style="display:none">
                No movies match your search.
            </p>
        </section>
        """)

print("""
</main>
<footer class="footer">

    <div class="footer-container">

        <div class="footer-box">
            <h2>MOVIE <span>X</span></h2>
            <p>
                Book tickets for the latest movies
                at your favourite theatres.
            </p>
        </div>

        <div class="footer-box">
            <h3>Quick Links</h3>
            <a href="home_page.py">Home</a>
            <a href="movie_page.py">Movies</a>
         
            <a href="contact.py">Contact</a>
        </div>

        <div class="footer-box">
            <h3>Contact Us</h3>
            <p><i class="fa-solid fa-phone"></i> 9597478053</p>
            <p><i class="fa-solid fa-envelope"></i> harinihaarini5456@gmail.com</p>
            <p><i class="fa-solid fa-location-dot"></i> Coimbatore</p>
        </div>

    </div>

    <div class="footer-bottom">
        <p>© 2026 Movie <span>X</span>. All rights reserved.</p>
    </div>

</footer>



<script>
const searchInput = document.getElementById("movieSearch");

if (searchInput) {
    searchInput.addEventListener("input", function () {
        const value = this.value.toLowerCase().trim();
        const cards = document.querySelectorAll(".movie-item");
        let visible = 0;

        cards.forEach(function (card) {
            const title = card.querySelector("h3").textContent.toLowerCase();
            const show = title.includes(value);

            card.style.display = show ? "" : "none";

            if (show) {
                visible++;
            }
        });

        const count = document.getElementById("movieCount");
        const empty = document.getElementById("noSearchResults");

        if (count) {
            count.textContent = visible + " movies found";
        }

        if (empty) {
            empty.style.display = visible ? "none" : "block";
        }
    });
}
</script>

</body>
</html>
""")
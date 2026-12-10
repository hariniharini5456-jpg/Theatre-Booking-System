#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import cgi
import cgitb
import html
import json
import pymysql
from pymysql.cursors import DictCursor
from typing import Any
cgitb.enable()
print("Content-Type: text/html; charset=utf-8\r\n")

form = cgi.FieldStorage()
movie_id = form.getfirst("movie_id", "").strip()

movie: dict[str, Any] | None = None
shows: list[dict[str, Any]] = []
theatres: list[dict[str, Any]] = []
dates = []
db_error = ""


def safe(value):
    return html.escape("" if value is None else str(value), quote=True)


def poster_path(value):
    if not value:
        return "img/no-poster.jpg"

    value = str(value).strip().replace("\\", "/")

    if value.startswith(("http://", "https://", "/")) or "/" in value:
        return value

    return "uploads/" + value


# ================= DATABASE CONNECTION =================
# ================= DATABASE CONNECTION =================

try:
    if not movie_id.isdigit():
        raise ValueError("Please select a movie from the Movies page.")

    con = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="theatre",
        charset="utf8mb4",
        cursorclass=DictCursor
    )

    try:
        with con.cursor() as cur:

            # Fetch selected movie
            cur.execute("""
                SELECT
                    id AS movie_id,
                    movie_title AS movie_name,
                    genre,
                    language,
                    duration,
                    release_date,
                    certificate,
                    movie_poster AS poster
                FROM movie_reg
                WHERE id = %s
                LIMIT 1
            """, (int(movie_id),))

            movie = cur.fetchone()

            # Fetch real theatres and shows
            if movie:
                cur.execute("""
                    SELECT
                        ms.show_id,
                        ms.movie_id,
                        ms.theatre_id,
                        ms.screen_name,
                        ms.show_date,
                        ms.show_time,
                        ms.ticket_price,
                        ms.available_seats,
                        t.theatre_name,
                        t.city,
                        t.area,
                        t.full_address
                    FROM movieshow AS ms
                    INNER JOIN add_theatres AS t
                        ON ms.theatre_id = t.theatre_id
                    WHERE ms.movie_id = %s
                      AND ms.show_date >= CURDATE()
                    ORDER BY ms.show_date, t.theatre_name, ms.show_time
                """, (int(movie_id),))

                shows = cur.fetchall()

                # Get dates from actual shows
                dates = sorted({
                    row["show_date"]
                    for row in shows
                    if row.get("show_date") is not None
                })

                # Group shows by theatre
                theatre_dict = {}

                for show in shows:
                    tid = show["theatre_id"]

                    if tid not in theatre_dict:
                        theatre_dict[tid] = {
                            "name": show["theatre_name"],
                            "city": show["city"],
                            "area": show["area"],
                            "address": show["full_address"],
                            "shows": []
                        }

                    theatre_dict[tid]["shows"].append(show)

                theatres = list(theatre_dict.values())

    finally:
        con.close()

except Exception as e:
    db_error = str(e)

# ================= HTML HEADER =================

print("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>MovieX - Choose Theatre</title>

<link rel="stylesheet"
 href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">

<link rel="stylesheet"
 href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #020b14;
    color: #fff;
    font-family: Arial, Helvetica, sans-serif;
}

a {
    text-decoration: none;
}

.moviex-header {
    min-height: 70px;
    background: #020b14;
    border-bottom: 1px solid #173047;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 6%;
    gap: 20px;
    position: sticky;
    top: 0;
    z-index: 1000;
}

.logo {
    color: #fff;
    font-size: 29px;
    font-weight: 800;
}

.logo span,
.footer-logo span {
    color: #ff2638;
}

.nav-menu {
    display: flex;
    flex-wrap: wrap;
    gap: 25px;
}

.nav-menu a {
    color: #fff;
    font-size: 14px;
}

.nav-menu a:hover {
    color: #ff2638;
}

.profile-icon {
    width: 42px;
    height: 42px;
    background: #ff2638;
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
}

.page-wrap {
    max-width: 1100px;
    margin: auto;
    padding: 35px 18px 60px;
}

.back-link {
    display: inline-block;
    color: #9eabb8;
    margin-bottom: 20px;
}

.back-link:hover {
    color: #fff;
}

.page-title {
    font-size: clamp(28px, 4vw, 42px);
    font-weight: 800;
    margin-bottom: 8px;
}

.muted {
    color: #9eabb8;
}

.movie-summary {
    display: flex;
    gap: 20px;
    align-items: center;
    background: #091725;
    border: 1px solid #20384d;
    border-radius: 16px;
    padding: 20px;
    margin: 25px 0 30px;
}

.poster {
    width: 110px;
    height: 150px;
    object-fit: cover;
    border-radius: 9px;
    background: #17212e;
}

.movie-summary h2 {
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 8px;
}

.meta {
    display: flex;
    flex-wrap: wrap;
    gap: 10px 18px;
    color: #b9c3ce;
    font-size: 14px;
}

.section-title {
    font-size: 23px;
    font-weight: 800;
    margin: 30px 0 18px;
}

.date-list {
    display: flex;
    gap: 10px;
    overflow-x: auto;
    padding: 2px 2px 12px;
}

.date-option {
    min-width: 85px;
    background: #0a1724;
    border: 1px solid #2a4054;
    border-radius: 10px;
    color: #fff;
    padding: 12px 10px;
    text-align: center;
    cursor: pointer;
}

.date-option.active {
    border-color: #ff2638;
    background: #29111a;
}

.date-option strong {
    display: block;
    font-size: 20px;
}

.date-option span {
    font-size: 12px;
    color: #aab4bd;
}

.theatre-card {
    background: #091725;
    border: 1px solid #20384d;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 16px;
}

.theatre-top {
    display: flex;
    justify-content: space-between;
    gap: 15px;
    align-items: flex-start;
}

.theatre-name {
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 5px;
}

.location {
    color: #9eabb8;
    font-size: 13px;
}

.showtimes {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 20px;
}

.showtime {
    border: 1px solid #2c536a;
    border-radius: 8px;
    padding: 10px 14px;
    background: #07121d;
    color: #d5e4ee;
    font-size: 14px;
    cursor: pointer;
}

.showtime:hover,
.showtime.selected {
    border-color: #ff2638;
    background: #2b1119;
    color: #fff;
}

.continue-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 15px;
    background: #091725;
    border: 1px solid #20384d;
    border-radius: 12px;
    padding: 18px;
    margin-top: 25px;
}

.selected-summary {
    color: #b9c3ce;
    font-size: 14px;
    line-height: 1.7;
    overflow-wrap: anywhere;
}

.btn-moviex {
    background: #ff2638;
    color: #fff;
    border: 0;
    border-radius: 8px;
    padding: 13px 20px;
    font-weight: 700;
    white-space: nowrap;
    cursor: pointer;
}

.btn-moviex:hover {
    background: #d91c2c;
    color: #fff;
}

.btn-moviex:disabled {
    opacity: .45;
    cursor: not-allowed;
}

.moviex-footer {
    border-top: 1px solid #203a50;
    background: #020b14;
    padding: 30px 7% 20px;
}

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
@media(max-width: 700px) {
    .moviex-header {
        padding: 14px 18px;
        flex-wrap: wrap;
    }

    .nav-menu {
        order: 3;
        width: 100%;
        justify-content: center;
        gap: 15px;
    }

    .movie-summary {
        align-items: flex-start;
        padding: 14px;
        gap: 14px;
    }

    .poster {
        width: 88px;
        height: 125px;
    }

    .movie-summary h2 {
        font-size: 21px;
    }

    .continue-row {
        align-items: stretch;
        flex-direction: column;
    }

    .btn-moviex {
        width: 100%;
    }

    .footer-grid {
        grid-template-columns: 1fr;
    }
}
</style>
</head>

<body>

<header class="moviex-header">
    <a href="home_page.py" class="logo">
        MOVIE<span>X</span>
    </a>

    <nav class="nav-menu">
        <a href="home_page.py">Home</a>
        <a href="movie_page.py">Movies</a>
        <a href="my_bookings.py">My Bookings</a>
        <a href="contact.py">Contact</a>
    </nav>

    <a href="profile.py" class="profile-icon" title="Profile">
        <i class="fa-solid fa-user"></i>
    </a>
</header>

<main class="page-wrap">

<a class="back-link" href="movie_page.py">
    <i class="fa-solid fa-arrow-left"></i> Back to Movies
</a>

<h1 class="page-title">Choose Your Theatre</h1>
<p class="muted">
    Select a date, theatre and showtime to continue booking.
</p>
""")

# ================= ERROR HANDLING =================

if db_error:
    print("""
    <div class="alert alert-danger">
        <h5>Unable to load the selected movie</h5>
        <p>Check MySQL and your theatre database.</p>
        <pre style="white-space:pre-wrap">""")
    print(safe(db_error))
    print("</pre></div>")

elif not movie:
    print("""
    <div class="alert alert-dark">
        <h5>No movie selected</h5>
        <p>Please return to the Movies page and click Book Now.</p>
        <a class="btn btn-danger" href="movie_page.py">Browse Movies</a>
    </div>
    """)

else:
    movie_name = str(movie.get("movie_name") or "")

    print('<section class="movie-summary">')

    print(
        '<img class="poster" src="' +
        safe(poster_path(movie.get("poster"))) +
        '" alt="' + safe(movie_name) +
        '" onerror="this.onerror=null;this.src=\'img/no-poster.jpg\';">'
    )

    print("<div><h2>" + safe(movie_name) + "</h2>")
    print('<div class="meta">')

    print(
        '<span><i class="fa-solid fa-film"></i> ' +
        (safe(movie.get("genre")) or "Genre not announced") +
        "</span>"
    )

    print(
        '<span><i class="fa-solid fa-language"></i> ' +
        (safe(movie.get("language")) or "Language not announced") +
        "</span>"
    )

    print(
        '<span><i class="fa-regular fa-clock"></i> ' +
        (safe(movie.get("duration")) or "Duration not announced") +
        "</span>"
    )

    print(
        '<span><i class="fa-solid fa-certificate"></i> ' +
        (safe(movie.get("certificate")) or "N/A") +
        "</span>"
    )

    print("</div></div></section>")

    # ================= DATE SELECTION =================

    print('<h2 class="section-title">1. Select Date</h2>')

    if not dates:
        print('<div class="alert alert-warning">No upcoming shows are available for this movie.</div>')
    else:
        print('<div class="date-list" id="dateList">')

        for index, show_date in enumerate(dates):
            active = " active" if index == 0 else ""

            print(
                '<button type="button" class="date-option' + active +
                '" data-date="' + show_date.isoformat() + '">'
            )

            print("<span>" + safe(show_date.strftime("%a")) + "</span>")
            print("<strong>" + safe(show_date.strftime("%d")) + "</strong>")
            print("<span>" + safe(show_date.strftime("%b")) + "</span>")
            print("</button>")

        print("</div>")

    # ================= REAL THEATRE AND SHOWTIME SELECTION =================

    print('<h2 class="section-title">2. Select Theatre and Showtime</h2>')

    if not theatres:
        print('<div class="alert alert-warning">No theatres or showtimes have been added for this movie yet.</div>')

    for theatre in theatres:

        print('<section class="theatre-card">')

        location_text = ", ".join(
            str(part) for part in (theatre["area"], theatre["city"]) if part
        )

        print(
            '<div class="theatre-top"><div>' +
            '<div class="theatre-name">' +
            safe(theatre["name"]) + '</div>' +
            '<div class="location"><i class="fa-solid fa-location-dot"></i> ' +
            safe(location_text) + '</div></div></div>'
        )

        if theatre.get("address"):
            print(
                '<div class="location mt-2">' +
                safe(theatre["address"]) +
                '</div>'
            )

        print('<div class="showtimes">')

        for show in theatre["shows"]:

            print(
                '<button type="button" class="showtime" ' +
                'data-show-id="' + safe(show["show_id"]) + '" ' +
                'data-date="' + safe(show["show_date"].isoformat()) + '" ' +
                'data-theatre="' + safe(theatre["name"]) + '" ' +
                'data-screen="' + safe(show["screen_name"]) + '" ' +
                'data-time="' + safe(show["show_time"]) + '" ' +
                'data-price="' + safe(show["ticket_price"]) + '">' +
                safe(show["show_time"]) +
                ' <small>| Rs. ' + safe(show["ticket_price"]) +
                '</small></button>'
            )

        print('</div></section>')

    # ================= CONTINUE TO SEATS =================

    if theatres and dates:

        print("""
        <div class="continue-row">
            <div class="selected-summary" id="selectedSummary">
                <strong>Selected show</strong><br>
                Choose a showtime to continue.
            </div>

            <button type="button" class="btn-moviex"
                    id="continueButton" disabled>
                Choose Seats <i class="fa-solid fa-arrow-right"></i>
            </button>
        </div>
        """)

        print("<script>")

        print(
            "let selectedDate = " +
            json.dumps(dates[0].isoformat()) + ";"
        )

        print("""
        let selectedShow = null;

        function filterShowsByDate() {

            document.querySelectorAll(".showtime").forEach(function(button) {

                button.style.display =
                    button.dataset.date === selectedDate
                    ? "inline-block"
                    : "none";

            });
        }

        // DATE SELECTION
        document.querySelectorAll(".date-option").forEach(function(button) {

            button.addEventListener("click", function() {

                document.querySelectorAll(".date-option").forEach(function(item) {
                    item.classList.remove("active");
                });

                button.classList.add("active");

                selectedDate = button.dataset.date;
                selectedShow = null;

                document.querySelectorAll(".showtime").forEach(function(item) {
                    item.classList.remove("selected");
                });

                filterShowsByDate();
                updateSummary();

            });

        });

        // SHOWTIME SELECTION
        document.querySelectorAll(".showtime").forEach(function(button) {

            button.addEventListener("click", function() {

                document.querySelectorAll(".showtime").forEach(function(item) {
                    item.classList.remove("selected");
                });

                button.classList.add("selected");

                selectedShow = {
                    show_id: button.dataset.showId,
                    theatre: button.dataset.theatre,
                    screen: button.dataset.screen,
                    time: button.dataset.time,
                    date: button.dataset.date,
                    price: button.dataset.price
                };

                updateSummary();

            });

        });

        // UPDATE SELECTED SHOW SUMMARY
        function updateSummary() {

            const summary = document.getElementById("selectedSummary");
            const continueButton = document.getElementById("continueButton");

            if (!selectedShow) {

                summary.textContent = "Choose a showtime to continue.";
                continueButton.disabled = true;

                return;
            }

            summary.textContent =
                selectedShow.theatre + " | " +
                selectedShow.date + " | " +
                selectedShow.time + " | Screen " +
                selectedShow.screen + " | Rs. " +
                selectedShow.price;

            continueButton.disabled = false;

        }

        filterShowsByDate();

        // GO TO SEAT SELECTION
        document.getElementById("continueButton").addEventListener("click", function() {

            if (!selectedShow) {

                alert("Please select a showtime first.");
                return;

            }

            window.location.href =
                "seat.py?show_id=" +
                encodeURIComponent(selectedShow.show_id);

        });
        """)

        print("</script>")


# ================= FOOTER =================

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

</body>
</html>
""")
#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

print("""
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
   <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  </head>
  <style>
 <style>

/* =========================================================
   MOVIEX - GLOBAL
========================================================= */

* {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      body {
        font-family: Arial, Helvetica, sans-serif;
        background: #020b14;
        color: #ffffff;
        min-height: 100vh;
      }

      a {
        text-decoration: none;
      }

      button,
      input,
      select {
        font-family: inherit;
      }

      /* =========================
           HEADER
        ========================= */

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

      /* ======================



/* =========================================================
   HERO / CAROUSEL
========================================================= */

/* MOVIEX HERO CAROUSEL */
#demo {
    position: relative;
    overflow: hidden;
    border-radius: 16px;
    background: #080d18;
}

/* Banner images */
#demo .carousel-item img {
    display: block;
    width: 100%;
    height: 420px;
    object-fit: cover;
    object-position: center;
}

/* Dark overlay for readable text */
#demo .carousel-item {
    position: relative;
}

#demo .carousel-item::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        90deg,
        rgba(0, 0, 0, .78) 0%,
        rgba(0, 0, 0, .38) 48%,
        rgba(0, 0, 0, .05) 100%
    );
    pointer-events: none;
}

/* Caption alignment */
#demo .carousel-caption {
    position: absolute;
    z-index: 2;
    top: 50%;
    left: 7%;
    right: auto;
    bottom: auto;
    width: min(520px, 75%);
    padding: 0;
    transform: translateY(-50%);
    text-align: left;
}

/* Heading */
#demo .carousel-caption h1 {
    margin-bottom: 16px;
    color: #fff;
    font-size: clamp(28px, 4vw, 48px);
    font-weight: 800;
    line-height: 1.15;
}

/* Description */
#demo .carousel-caption p {
    max-width: 420px;
    margin: 0;
    color: #e2e5ec;
    font-size: clamp(13px, 1.5vw, 17px);
    line-height: 1.7;
}

/* Highlight */
#demo .carousel-caption .text-danger {
    color: #ff3946 !important;
}

/* Navigation arrows */
#demo .carousel-control-prev,
#demo .carousel-control-next {
    z-index: 3;
    width: 6%;
}

/* Slide indicators */
#demo .carousel-indicators {
    z-index: 4;
    margin-bottom: 15px;
}

#demo .carousel-indicators button {
    width: 24px;
    height: 4px;
    border: 0;
    border-radius: 5px;
}

/* TABLET */
@media (max-width: 768px) {
    #demo .carousel-item img {
        height: 330px;
    }

    #demo .carousel-caption {
        left: 8%;
        width: 78%;
    }

    #demo .carousel-caption h1 {
        font-size: clamp(25px, 5vw, 36px);
    }
}

/* MOBILE */
@media (max-width: 480px) {
    #demo {
        border-radius: 10px;
    }

    #demo .carousel-item img {
        height: 260px;
    }

    #demo .carousel-caption {
        left: 8%;
        width: 78%;
    }

    #demo .carousel-caption h1 {
        margin-bottom: 8px;
        font-size: 24px;
        line-height: 1.15;
    }

    #demo .carousel-caption p {
        font-size: 12px;
        line-height: 1.5;
    }

    #demo .carousel-indicators {
        margin-bottom: 8px;
    }
}


/* =========================================================
   VIEW ALL
========================================================= */


/* =========================================================
   MOVIE CARDS
========================================================= */

/* MOVIE POSTER CARDS */
.movie-card {
    height: 100%;
    overflow: hidden;
    border-radius: 16px;
    background: #111827;
    border: 1px solid rgba(255,255,255,.08);
    cursor: pointer;
    transition: transform .35s ease,
                box-shadow .35s ease;
}

.movie-card:hover {
    transform: translateY(-7px);
    box-shadow: 0 18px 40px rgba(0,0,0,.45);
}

.movie-img {
    display: block;
    width: 100%;
    height: 360px;
    object-fit: cover;
    object-position: center;
    transition: transform .5s ease;
}

.movie-card:hover .movie-img {
    transform: scale(1.06);
}

/* POSTER POPUP */
.poster-popup {
    position: relative;
    overflow: hidden;
    align-items: center;
    background: #080d18;
    border: 1px solid rgba(255,255,255,.15);
    border-radius: 16px;
}

.popup-close {
    position: absolute;
    top: 15px;
    right: 15px;
    z-index: 2;
    padding: 9px;
    border-radius: 50%;
    background-color: rgba(0,0,0,.7);
}

.popup-poster {
    display: block;
    width: 100%;
    max-height: 85vh;
    object-fit: contain;
}

/* RESPONSIVE */
@media (max-width: 767px) {
    .movie-img {
        height: 400px;
    }

    .popup-poster {
        max-height: 80vh;
    }
}

@media (max-width: 400px) {
    .movie-img {
        height: 340px;
    }
}


/* =========================================================
   THEATRE CARDS
========================================================= */

.theatre-card {
    height: 100%;

    border-radius: 15px;

    overflow: hidden;

    transition: 0.3s ease;
}

.theatre-card img {
    width: 100%;

    height: 220px;

    object-fit: cover;
}

.theatre-card:hover {
    transform: translateY(-8px);
}

.theatre-card .card-body {
    background: #0d1326;
}

.theatre-card .card-body p {
    color: #d0d0d0;

    margin-bottom: 0;
}


/* =========================================================
   FOOTER
========================================================= */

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
========================================================= */

@media (max-width: 768px) {

    body {
        overflow-x: hidden;
    }


    /* Navbar */

    .navbar {
        padding: 10px 0;
    }

    .navbar-brand {
        font-size: 32px;
    }

    .navbar-nav .nav-link {
        font-size: 16px;

        margin: 5px 0;
    }

    .navbar-nav .nav-link.active::after {
        display: none;
    }

    .icon-box {
        gap: 15px;
    }

    .fa-magnifying-glass,
    .fa-cart-shopping {
        font-size: 21px;
    }

    .login-btn {
        padding: 9px 16px;

        font-size: 14px;
    }


    /* Carousel */

    .carousel-item img {
        height: 430px;
    }

    .carousel-caption {
        top: 50%;

        left: 7%;

        width: 80%;
    }

    .carousel-caption h1 {
        font-size: 32px;
    }

    .carousel-caption p {
        font-size: 15px;
    }


    /* Hero */

    .hero-section {
        min-height: auto;

        padding: 60px 0;
    }

    .hero-title {
        font-size: 42px;
    }

    .hero-section p {
        font-size: 16px;
    }

    .hero-img {
        max-height: 350px;

        margin: 30px auto 0;
    }


    /* Features */

    .feature-box {
        margin-top: 20px;

        padding: 20px;

        gap: 20px;

        flex-direction: column;

        text-align: center;
    }


    /* Movies */

    .movie-img {
        height: 280px;
    }

    .movie-content {
        padding: 16px;
    }

    .movie-content h3 {
        font-size: 22px;
    }

    .movie-content p {
        font-size: 14px;
    }

    .book-btn {
        font-size: 16px;

        padding: 11px;
    }


    /* Theatre */

    .theatre-card img {
        height: 200px;
    }


    /* Modal */

    .movie-poster {
        height: 400px;
    }

    .movie-title {
        font-size: 32px;
    }

    .info-row h5 {
        font-size: 19px;
    }

    .info-row p {
        font-size: 15px;
    }


    /* Login */

    .login-box {
        padding: 25px 20px;

        border-radius: 18px;
    }

    .login-title {
        font-size: 26px;
    }


    /* Footer */

    .footer {
        padding: 45px 25px;

        margin-top: 50px;
    }

    .footer-container {
        gap: 30px;
    }

    .footer-box {
        width: 100%;
    }
}


/* =========================================================
   SMALL PHONES
========================================================= */

@media (max-width: 480px) {

    .navbar-brand {
        font-size: 28px;
    }

    .carousel-item img {
        height: 350px;
    }

    .carousel-caption {
        width: 85%;
    }

    .carousel-caption h1 {
        font-size: 26px;
    }

    .carousel-caption p {
        font-size: 13px;
    }

    .hero-title {
        font-size: 34px;
    }

    .movie-img {
        height: 250px;
    }

    .movie-poster {
        height: 320px;
    }

    .rating-box {
        font-size: 22px;
    }

    .select-btn {
        font-size: 17px;

        padding: 13px;
    }

    .input-box input {
        height: 55px;

        font-size: 15px;
    }

    .login-box .login-btn {
        height: 55px;

        font-size: 18px;
    }
}
/* THEATRES SECTION - LARGER LAYOUT */

.theatre-section {
    width: 96%;
    max-width: 1600px;
    margin: 60px auto !important;
    padding: 0 20px;
}

.theatre-title {
    margin-bottom: 30px;
}

.theatre-title h2 {
    font-size: 36px;
    letter-spacing: 1px;
}

.theatre-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 30px;
}

.theatre-card {
    width: 100%;
    min-width: 0;
    border-radius: 16px;
    overflow: hidden;
    background: #0d1326 !important;
    transition: 0.3s ease;
}

.theatre-card img {
    width: 100%;
    height: 300px !important;
    object-fit: cover;
}

.theatre-card .card-body {
    background: #0d1326;
    padding: 30px 20px;
}

.theatre-card h4 {
    font-size: 26px;
    margin-bottom: 18px;
}

.theatre-card p {
    font-size: 17px;
    line-height: 1.7;
    color: #ddd;
}

.theatre-card:hover {
    transform: translateY(-8px);
}

@media (max-width: 900px) {
    .theatre-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 600px) {
    .theatre-grid {
        grid-template-columns: 1fr;
    }

    .theatre-card img {
        height: 240px !important;
    }
}

/* =========================================================
   VERY SMALL PHONES
========================================================= */

@media (max-width: 360px) {

    .navbar-brand {
        font-size: 25px;
    }

    .carousel-item img {
        height: 300px;
    }

    .carousel-caption h1 {
        font-size: 22px;
    }

    .carousel-caption p {
        font-size: 12px;
    }

    .hero-title {
        font-size: 30px;
    }

    .movie-img {
        height: 220px;
    }
}

</style>

       
      </head>
      <body>


        <header class="moviex-header">
      <a href="movie.html" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py" class="active"> Home </a>

        <a href="movie_page.py"> Movies </a>

    

        <a href="my_bookings.py"> My Bookings </a>

        <a href="contact.py"> Contact </a>
      </nav>



        <a href="profile.py" class="profile-icon">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>
<div class="container mt-4">


<!-- MOVIEX HERO CAROUSEL -->
<div id="demo"
     class="carousel slide"
     data-bs-ride="carousel"
     data-bs-interval="4000">

    <!-- INDICATORS -->
    <div class="carousel-indicators">

        <button type="button"
                data-bs-target="#demo"
                data-bs-slide-to="0"
                class="active"
                aria-current="true"
                aria-label="Slide 1">
        </button>

        <button type="button"
                data-bs-target="#demo"
                data-bs-slide-to="1"
                aria-label="Slide 2">
        </button>

        <button type="button"
                data-bs-target="#demo"
                data-bs-slide-to="2"
                aria-label="Slide 3">
        </button>

    </div>

    <!-- CAROUSEL IMAGES -->
    <div class="carousel-inner">

        <!-- SLIDE 1 -->
        <div class="carousel-item active">

            <img src="img/kgf banner.jpeg"
                 class="d-block w-100"
                 alt="KGF movie banner">

            <div class="carousel-caption text-start">

                <h1>
                    Book Your
                    <span class="text-danger">Movie Tickets</span>
                    Now!
                </h1>

                <p>
                    Watch the latest movies in your favourite theatres.
                </p>

            </div>
        </div>

        <!-- SLIDE 2 -->
        <div class="carousel-item">

            <img src="img/poster 2.jpeg"
                 class="d-block w-100"
                 alt="Featured movie banner">

            <div class="carousel-caption text-start">

                <h1>
                    Book Your
                    <span class="text-danger">Movie Tickets</span>
                    Now!
                </h1>

                <p>
                    Watch the latest movies in your favourite theatres.
                </p>

            </div>
        </div>

        <!-- SLIDE 3 -->
        <div class="carousel-item">

            <img src="img/poster 3.jpeg"
                 class="d-block w-100"
                 alt="Featured movie banner">

            <div class="carousel-caption text-start">

                <h1>
                    Book Your
                    <span class="text-danger">Movie Tickets</span>
                    Now!
                </h1>

                <p>
                    Watch the latest movies in your favourite theatres.
                </p>

            </div>
        </div>

    </div>

    <!-- PREVIOUS BUTTON -->
    <button class="carousel-control-prev"
            type="button"
            data-bs-target="#demo"
            data-bs-slide="prev"
            aria-label="Previous slide">

        <span class="carousel-control-prev-icon"
              aria-hidden="true"></span>

    </button>

    <!-- NEXT BUTTON -->
    <button class="carousel-control-next"
            type="button"
            data-bs-target="#demo"
            data-bs-slide="next"
            aria-label="Next slide">

        <span class="carousel-control-next-icon"
              aria-hidden="true"></span>

    </button>

</div>

             <!-----cards----------->

<section class="container py-5">

    <div class="d-flex justify-content-between align-items-center mb-4">
        <h2 class="text-white fw-bold">MOVIES</h2>

        <a href="movie_page.py" class="view-all">View All</a>
    </div>

    <div class="row g-4">

        <div class="col-lg-3 col-md-6 col-12">
            <div class="movie-card"
                 data-bs-toggle="modal"
                 data-bs-target="#moviePopup"
                 data-image="img/sec 1.jpg">
                <img src="img/sec 1.jpg" class="movie-img"
                     alt="Movie poster 1">
            </div>
        </div>

        <div class="col-lg-3 col-md-6 col-12">
            <div class="movie-card"
                 data-bs-toggle="modal"
                 data-bs-target="#moviePopup"
                 data-image="img/sec 2.jpeg">
                <img src="img/sec 2.jpeg" class="movie-img"
                     alt="Movie poster 2">
            </div>
        </div>

        <div class="col-lg-3 col-md-6 col-12">
            <div class="movie-card"
                 data-bs-toggle="modal"
                 data-bs-target="#moviePopup"
                 data-image="img/sec 3.jpeg">
                <img src="img/sec 3.jpeg" class="movie-img"
                     alt="Movie poster 3">
            </div>
        </div>

        <div class="col-lg-3 col-md-6 col-12">
            <div class="movie-card"
                 data-bs-toggle="modal"
                 data-bs-target="#moviePopup"
                 data-image="img/sec 4.jpeg">
                <img src="img/sec 4.jpeg" class="movie-img"
                     alt="Movie poster 4">
            </div>
        </div>

    </div>
</section>

<!-- POSTER POPUP -->
<div class="modal fade" id="moviePopup" tabindex="-1"
     aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
        <div class="modal-content poster-popup">

            <button type="button"
                    class="btn-close btn-close-white popup-close"
                    data-bs-dismiss="modal"
                    aria-label="Close"></button>

            <img src="" id="popupPoster"
                 class="popup-poster" alt="Selected movie poster">

        </div>
    </div>
</div>

<section class="theatre-section my-5">

    <div class="theatre-title">
        <h2 class="text-white fw-bold">THEATRES</h2>
    </div>

    <div class="theatre-grid">

        <div class="card theatre-card bg-dark text-white border-0">
            <img src="img/theatre1.jpeg" class="card-img-top">
            <div class="card-body text-center">
                <h4>INOX Prozon Mall</h4>
                <p><i class="fa-solid fa-location-dot"></i>
                S.F,201,Sathy Rd,Ganapathy Maa Nagar,Coimbatore</p>
            </div>
        </div>

        <div class="card theatre-card bg-dark text-white border-0">
            <img src="img/thaetre2.jpeg" class="card-img-top">
            <div class="card-body text-center">
                <h4>BroadWay Cinemas</h4>
                <p><i class="fa-solid fa-location-dot"></i>
                96,Broadway Square,off Avinashi Road,Indira Nagar,Coimbatore</p>
            </div>
        </div>

        <div class="card theatre-card bg-dark text-white border-0">
            <img src="img/theatre3.jpeg" class="card-img-top">
            <div class="card-body text-center">
                <h4>KG Cinemas</h4>
                <p><i class="fa-solid fa-location-dot"></i>
                3,Race course Rd,Gopalapuram,Coimbatore.</p>
            </div>
        </div>

    </div>
</section>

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
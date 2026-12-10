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

    <title>MovieX - PVR Cinemas</title>

    <!-- Bootstrap -->
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
      rel="stylesheet" />

    <!-- Font Awesome -->
    <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" />

    <style>
      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      body {
        background: #020b14;
        color: #ffffff;
        font-family: Arial, Helvetica, sans-serif;
        overflow-x: hidden;
      }

      a {
        text-decoration: none;
      }

      /* =========================
           HEADER
        ========================= */

      .moviex-header {
        height: 70px;
        background: #020b14;
        border-bottom: 1px solid #193246;

        display: flex;
        align-items: center;
        justify-content: space-between;

        padding: 0 6%;

        position: sticky;
        top: 0;
        z-index: 1000;
      }

      .logo {
        color: white;
        font-size: 29px;
        font-weight: 800;
      }

      .logo span {
        color: #ff2638;
      }

      .nav-menu {
        display: flex;
        align-items: center;
        gap: 38px;
      }

      .nav-menu a {
        color: #ffffff;
        font-size: 15px;
        transition: 0.3s;
      }

      .nav-menu a:hover {
        color: #ff2638;
      }

      .nav-menu .active {
        color: #ff2638;
      }

      .header-right {
        display: flex;
        align-items: center;
        gap: 14px;
      }

      .search-btn,
      .profile-btn {
        width: 42px;
        height: 42px;

        border-radius: 50%;

        display: flex;
        align-items: center;
        justify-content: center;
      }

      .search-btn {
        color: white;
        border: 1px solid #29465d;
      }

      .profile-btn {
        color: white;
        background: #ff2638;
      }

      .search-btn:hover {
        color: #ff2638;
        border-color: #ff2638;
      }

      /* =========================
           BACK BUTTON
        ========================= */

      .back-section {
        padding: 25px 6% 0;
      }

      .back-btn {
        display: inline-flex;
        align-items: center;
        gap: 9px;

        color: #ffffff;

        background: #081827;
        border: 1px solid #29465d;

        padding: 10px 17px;

        border-radius: 8px;

        font-size: 14px;

        transition: 0.3s;
      }

      .back-btn:hover {
        color: white;
        background: #ff2638;
        border-color: #ff2638;
      }

      /* =========================
           THEATRE BANNER
        ========================= */

      .theatre-banner {
        width: 88%;
        height: 330px;

        margin: 22px auto 0;

        position: relative;

        overflow: hidden;

        border-radius: 15px;

        background: #071521;

        border: 1px solid #1b3a50;
      }

      .theatre-banner img {
        width: 100%;
        height: 100%;

        object-fit: cover;
      }

      .banner-overlay {
        position: absolute;
        inset: 0;

        background: linear-gradient(
          to top,
          #020b14 5%,
          rgba(2, 11, 20, 0.75) 40%,
          rgba(2, 11, 20, 0.15) 100%
        );
      }

      .banner-content {
        position: absolute;

        left: 35px;
        bottom: 28px;
      }

      .banner-content h1 {
        font-size: 38px;
        font-weight: 800;

        margin-bottom: 10px;
      }

      .banner-content p {
        color: #d2d9df;
        font-size: 15px;
        margin-bottom: 8px;
      }

      .banner-rating {
        color: #ffc107;
        font-size: 15px;
      }

      .banner-rating span {
        color: #b9c2ca;
        margin-left: 5px;
      }

      /* =========================
           THEATRE INFO
        ========================= */

      .theatre-info {
        width: 88%;
        margin: 20px auto 0;

        display: flex;
        align-items: center;
        justify-content: space-between;

        gap: 20px;

        padding-bottom: 25px;

        border-bottom: 1px solid #193246;
      }

      .location {
        color: #b7c1ca;
        font-size: 14px;
      }

      .location i {
        color: #ff2638;
        margin-right: 7px;
      }

      .amenities {
        display: flex;
        gap: 22px;
        flex-wrap: wrap;
      }

      .amenity {
        color: #c9d1d8;
        font-size: 13px;
      }

      .amenity i {
        margin-right: 6px;
        color: #ffffff;
      }

      /* =========================
           DATE SECTION
        ========================= */

      .shows-section {
        width: 88%;
        margin: 30px auto 0;
      }

      .section-title {
        font-size: 26px;
        font-weight: 700;
        margin-bottom: 20px;
      }

      .date-list {
        display: flex;
        gap: 10px;

        overflow-x: auto;

        padding-bottom: 8px;
      }

      .date-list::-webkit-scrollbar {
        height: 4px;
      }

      .date-list::-webkit-scrollbar-thumb {
        background: #ff2638;
        border-radius: 5px;
      }

      .date-btn {
        min-width: 92px;

        padding: 11px 13px;

        border-radius: 9px;

        border: 1px solid #28465d;

        background: #071724;

        color: #c9d2d9;

        cursor: pointer;

        transition: 0.3s;
      }

      .date-btn .day {
        display: block;
        font-size: 12px;
        margin-bottom: 4px;
      }

      .date-btn .date {
        display: block;
        font-size: 17px;
        font-weight: 700;
      }

      .date-btn:hover {
        border-color: #ff2638;
      }

      .date-btn.active {
        background: #ff2638;
        border-color: #ff2638;
        color: white;
      }

      /* =========================
           MOVIE CARD
        ========================= */

      .movie-list {
        margin-top: 30px;

        display: flex;
        flex-direction: column;

        gap: 18px;
      }

      .movie-card {
        background: #061522;

        border: 1px solid #1b3a52;

        border-radius: 13px;

        padding: 20px;

        transition: 0.3s;
      }

      .movie-card:hover {
        border-color: #ff2638;

        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
      }

      .movie-main {
        display: flex;
        gap: 20px;
      }

      .movie-poster {
        width: 125px;
        height: 175px;

        object-fit: cover;

        border-radius: 8px;

        background: #101f2c;

        flex-shrink: 0;
      }

      .movie-details {
        flex: 1;
      }

      .movie-title {
        font-size: 24px;
        font-weight: 700;

        margin-bottom: 8px;
      }

      .movie-meta {
        color: #aeb9c2;

        font-size: 13px;

        line-height: 1.7;

        margin-bottom: 12px;
      }

      .movie-tags {
        display: flex;
        gap: 7px;
        flex-wrap: wrap;
      }

      .tag {
        border: 1px solid #29465d;

        background: #0d2030;

        color: #cbd3da;

        border-radius: 5px;

        padding: 4px 8px;

        font-size: 11px;
      }

      .movie-description {
        color: #8998a4;

        font-size: 13px;

        line-height: 1.5;

        margin-top: 13px;

        max-width: 700px;
      }

      /* =========================
           SHOW TIMES
        ========================= */

      .show-section {
        margin-top: 20px;

        padding-top: 18px;

        border-top: 1px solid #193246;
      }

      .show-heading {
        font-size: 14px;

        font-weight: 700;

        margin-bottom: 12px;
      }

      .show-times {
        display: flex;

        gap: 10px;

        flex-wrap: wrap;
      }

      .show-time {
        min-width: 100px;

        padding: 9px 13px;

        border-radius: 7px;

        border: 1px solid #ff2638;

        background: transparent;

        color: #ffffff;

        cursor: pointer;

        font-size: 13px;

        transition: 0.3s;
      }

      .show-time:hover {
        background: #ff2638;
      }

      .show-time.selected {
        background: #ff2638;
      }

      /* =========================
           BOOK BUTTON
        ========================= */

      .book-area {
        margin-top: 18px;
      }

      .book-btn {
        width: 190px;
        height: 44px;

        border: none;

        border-radius: 7px;

        background: #ff2638;

        color: white;

        font-size: 14px;

        font-weight: 700;

        cursor: pointer;

        transition: 0.3s;
      }

      .book-btn:hover {
        background: #e91e30;
        transform: translateY(-1px);
      }

      .book-btn i {
        margin-left: 7px;
      }

      /* =========================
           FOOTER
        ========================= */

    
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

      /* =========================
           MOBILE
        ========================= */

      @media (max-width: 768px) {
        .moviex-header {
          height: 64px;
          padding: 0 16px;
        }

        .logo {
          font-size: 23px;
        }

        .nav-menu {
          display: none;
        }

        .search-btn,
        .profile-btn {
          width: 38px;
          height: 38px;
        }

        .back-section {
          padding: 18px 16px 0;
        }

        .theatre-banner {
          width: 92%;
          height: 230px;
          margin-top: 15px;
          border-radius: 11px;
        }

        .banner-content {
          left: 20px;
          bottom: 20px;
        }

        .banner-content h1 {
          font-size: 27px;
        }

        .banner-content p {
          font-size: 13px;
        }

        .theatre-info {
          width: 92%;

          align-items: flex-start;

          flex-direction: column;

          padding-bottom: 20px;
        }

        .amenities {
          gap: 12px;
        }

        .shows-section {
          width: 92%;
        }

        .section-title {
          font-size: 22px;
        }

        .movie-card {
          padding: 15px;
        }

        .movie-main {
          gap: 13px;
        }

        .movie-poster {
          width: 90px;
          height: 130px;
        }

        .movie-title {
          font-size: 19px;
        }

        .movie-meta {
          font-size: 12px;
        }

        .movie-description {
          font-size: 12px;
        }

        .show-time {
          min-width: 88px;
          font-size: 11px;
          padding: 8px 8px;
        }

        .book-btn {
          width: 100%;
        }

        .footer-grid {
          grid-template-columns: 1fr;
          gap: 25px;
        }

        .moviex-footer {
          padding: 30px 20px 20px;
        }
      }

      @media (max-width: 430px) {
        .movie-poster {
          width: 78px;
          height: 115px;
        }

        .movie-title {
          font-size: 17px;
        }

        .movie-meta {
          font-size: 11px;
        }

        .tag {
          font-size: 9px;
          padding: 3px 6px;
        }

        .show-time {
          min-width: 80px;
          padding: 7px 5px;
        }
      }
    </style>
  </head>

  <body>
    <!-- =========================
         HEADER
    ========================= -->

    <header class="moviex-header">
      <a href="home_page.py" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py"> Home </a>

        <a href="movie_page.py"> Movies </a>

        <a href="theatre.py" class="active"> Theatres </a>

        <a href="dashboard.py"> Dashboard </a>

        <a href="contact.py"> Contact </a>
      </nav>



        <a href="profile.py" class="profile-btn">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>

    <!-- =========================
         BACK
    ========================= -->

    <div class="back-section">
      <a href="theatre.py" class="back-btn">
        <i class="fa-solid fa-arrow-left"></i>

        Back to Theatres
      </a>
    </div>

    <!-- =========================
         THEATRE BANNER
    ========================= -->

    <section class="theatre-banner">
      <img src="images/pvr.jpg" alt="PVR Cinemas" />

      <div class="banner-overlay"></div>

      <div class="banner-content">
        <h1>PVR Cinemas</h1>

        <p>
          <i class="fa-solid fa-location-dot"></i>

          RS Puram, Coimbatore
        </p>

        <div class="banner-rating">
          <i class="fa-solid fa-star"></i>

          4.5

          <span> (2.1K Reviews) </span>
        </div>
      </div>
    </section>

    <!-- =========================
         THEATRE INFO
    ========================= -->

    <section class="theatre-info">
      <div class="location">
        <i class="fa-solid fa-location-dot"></i>

        RS Puram, Coimbatore
      </div>

      <div class="amenities">
        <span class="amenity">
          <i class="fa-solid fa-car"></i>

          Parking
        </span>

        <span class="amenity">
          <i class="fa-solid fa-utensils"></i>

          Food
        </span>

        <span class="amenity">
          <i class="fa-solid fa-volume-high"></i>

          Dolby Atmos
        </span>

        <span class="amenity">
          <i class="fa-solid fa-tv"></i>

          4K Screen
        </span>
      </div>
    </section>

    <!-- =========================
         SHOWS
    ========================= -->

    <section class="shows-section">
      <h2 class="section-title">Select Date</h2>

      <!-- DATE BUTTONS -->

      <div class="date-list">
        <button class="date-btn active" onclick="selectDate(this)">
          <span class="day"> TODAY </span>

          <span class="date"> 29 </span>
        </button>

        <button class="date-btn" onclick="selectDate(this)">
          <span class="day"> WED </span>

          <span class="date"> 30 </span>
        </button>

        <button class="date-btn" onclick="selectDate(this)">
          <span class="day"> THU </span>

          <span class="date"> 01 </span>
        </button>

        <button class="date-btn" onclick="selectDate(this)">
          <span class="day"> FRI </span>

          <span class="date"> 02 </span>
        </button>

        <button class="date-btn" onclick="selectDate(this)">
          <span class="day"> SAT </span>

          <span class="date"> 03 </span>
        </button>

        <button class="date-btn" onclick="selectDate(this)">
          <span class="day"> SUN </span>

          <span class="date"> 04 </span>
        </button>
      </div>

      <!-- =========================
             MOVIE LIST
        ========================= -->

      <div class="movie-list">
        <!-- =========================
                 LEO
            ========================= -->

        <div class="movie-card">
          <div class="movie-main">
            <img src="img/leo.jpeg" alt="LEO" class="movie-poster" />

            <div class="movie-details">
              <h3 class="movie-title">LEO</h3>

              <div class="movie-meta">
                Tamil
                <br />

                2h 49m • U/A
              </div>

              <div class="movie-tags">
                <span class="tag"> Action </span>

                <span class="tag"> Thriller </span>

                <span class="tag"> Drama </span>
              </div>
            </div>
          </div>

          <p class="movie-description">
            A mysterious man with a violent past is forced back into a dangerous
            world.
          </p>

          <div class="show-section">
            <div class="show-heading">Available Show Timings</div>

            <div class="show-times">
              <button class="show-time" onclick="selectTime(this)">
                10:00 AM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                01:30 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                04:30 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                07:00 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                09:45 PM
              </button>
            </div>

            <div class="book-area">
              <button class="book-btn" onclick="bookTickets('LEO')">
                Book Tickets

                <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
          </div>
        </div>

        <!-- =========================
                 JAILER
            ========================= -->

        <div class="movie-card">
          <div class="movie-main">
            <img src="img/jailer.jpeg" alt="Jailer" class="movie-poster" />

            <div class="movie-details">
              <h3 class="movie-title">Jailer</h3>

              <div class="movie-meta">
                Tamil
                <br />

                2h 48m • U/A
              </div>

              <div class="movie-tags">
                <span class="tag"> Action </span>

                <span class="tag"> Crime </span>

                <span class="tag"> Drama </span>
              </div>
            </div>
          </div>

          <p class="movie-description">
            A retired jailer is forced back into action to protect his family.
          </p>

          <div class="show-section">
            <div class="show-heading">Available Show Timings</div>

            <div class="show-times">
              <button class="show-time" onclick="selectTime(this)">
                09:30 AM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                12:45 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                03:45 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                06:45 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                10:15 PM
              </button>
            </div>

            <div class="book-area">
              <button class="book-btn" onclick="bookTickets('Jailer')">
                Book Tickets

                <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
          </div>
        </div>

        <!-- =========================
                 GOAT
            ========================= -->

        <div class="movie-card">
          <div class="movie-main">
            <img src="images/goat.jpg" alt="GOAT" class="movie-poster" />

            <div class="movie-details">
              <h3 class="movie-title">GOAT</h3>

              <div class="movie-meta">
                Tamil
                <br />

                3h 03m • U/A
              </div>

              <div class="movie-tags">
                <span class="tag"> Action </span>

                <span class="tag"> Drama </span>

                <span class="tag"> Thriller </span>
              </div>
            </div>
          </div>

          <p class="movie-description">
            A high-stakes mission unfolds as a hidden past returns.
          </p>

          <div class="show-section">
            <div class="show-heading">Available Show Timings</div>

            <div class="show-times">
              <button class="show-time" onclick="selectTime(this)">
                10:15 AM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                01:15 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                04:15 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                07:15 PM
              </button>

              <button class="show-time" onclick="selectTime(this)">
                10:30 PM
              </button>
            </div>

            <div class="book-area">
              <button class="book-btn" onclick="bookTickets('GOAT')">
                Book Tickets

                <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================
         FOOTER
    ========================= -->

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

    <!-- =========================
         JAVASCRIPT
    ========================= -->

    <script>
      /* =========================
           DATE SELECTION
        ========================= */

      function selectDate(button) {
        const buttons = document.querySelectorAll(".date-btn");

        buttons.forEach(function (btn) {
          btn.classList.remove("active");
        });

        button.classList.add("active");
      }

      /* =========================
           SHOW TIME SELECTION
        ========================= */

      function selectTime(button) {
        const card = button.closest(".movie-card");

        const buttons = card.querySelectorAll(".show-time");

        buttons.forEach(function (btn) {
          btn.classList.remove("selected");
        });

        button.classList.add("selected");
      }

      /* =========================
           BOOK TICKETS
           FRONTEND ONLY FOR NOW
        ========================= */

      function bookTickets(movieName) {
        const card = event.currentTarget.closest(".movie-card");

        const selectedTime = card.querySelector(".show-time.selected");

        if (!selectedTime) {
          alert("Please select a show time first.");

          return;
        }

        const time = selectedTime.textContent.trim();

        /*
                FOR NOW:
                We only move to the
                frontend seat-selection page.

                Later this will be connected
                to Python CGI + MySQL.
            */

        window.location.href =
          "seat.py" +
          "?theatre=PVR%20Cinemas" +
          "&movie=" +
          encodeURIComponent(movieName) +
          "&time=" +
          encodeURIComponent(time);
      }
    </script>
  </body>
</html>
""")
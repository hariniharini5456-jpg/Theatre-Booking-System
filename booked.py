#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql, html
cgitb.enable()

form = cgi.FieldStorage()

booking_id = form.getfirst("booking_id", "").strip()

if not booking_id.isdigit():
    print("<h2>Invalid booking ID</h2>")
    raise SystemExit

con = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="theatre",
    charset="utf8mb4"
)

cur = con.cursor()

# FETCH SAVED BOOKING DETAILS

cur.execute("""
    SELECT
        b.booking_id,
        b.booking_code,
        b.ticket_count,
        b.ticket_price,
        b.convenience_fee,
        b.total_amount,
        b.payment_method,
        b.payment_status,

        mr.movie_title,
        th.theatre_name,
        th.city,
        th.area,

        ms.screen_name,
        ms.show_date,
        ms.show_time,

        GROUP_CONCAT(
            bs.seat_number
            ORDER BY bs.seat_number
            SEPARATOR ', '
        ) AS seats

    FROM bookings b

    INNER JOIN movieshow ms
        ON b.show_id = ms.show_id

    INNER JOIN movie_reg mr
        ON ms.movie_id = mr.id

    INNER JOIN add_theatres th
        ON ms.theatre_id = th.theatre_id

    INNER JOIN booked_seats bs
        ON b.booking_id = bs.booking_id

    WHERE b.booking_id = %s

    GROUP BY b.booking_id

    LIMIT 1
""", (int(booking_id),))

booking = cur.fetchone()

cur.close()
con.close()

if not booking:
    print("<h2>Booking record not found.</h2>")
    raise SystemExit

(
    db_booking_id,
    booking_code,
    ticket_count,
    ticket_price,
    convenience_fee,
    total_amount,
    payment_method,
    payment_status,
    movie_title,
    theatre_name,
    city,
    area,
    screen_name,
    show_date,
    show_time,
    seats
) = booking

# PREPARE SAFE DISPLAY VALUES

replacements = {
    "{{BOOKING_ID}}": html.escape(str(booking_code)),
    "{{MOVIE}}": html.escape(str(movie_title)),
    "{{THEATRE}}": html.escape(str(theatre_name)),
    "{{DATE}}": html.escape(str(show_date)),
    "{{TIME}}": html.escape(str(show_time)),
    "{{SCREEN}}": html.escape(str(screen_name)),
    "{{SEATS}}": html.escape(str(seats or "")),
    "{{TICKETS}}": html.escape(str(ticket_count)),
    "{{TOTAL}}": html.escape(f"{float(total_amount):.2f}"),
}

page = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <title>MovieX - Booking Confirmation</title>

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
        box-sizing: border-box;
      }

      body {
        margin: 0;
        background: #080b12;
        color: #ffffff;
        font-family: Arial, Helvetica, sans-serif;
      }

      /* =====================================================
           HEADER
        ===================================================== */

      .moviex-header {
        background: #0c1018;
        border-bottom: 1px solid #1d2430;
        padding: 15px 0;
      }

      .logo {
        color: #ff2638;
        font-size: 25px;
        font-weight: 900;
        text-decoration: none;
        letter-spacing: 1px;
      }

      .navbar-nav {
        gap: 25px;
      }

      .nav-link {
        color: #b9c0cb !important;
        font-size: 14px;
        font-weight: 600;
      }

      .nav-link:hover {
        color: #ffffff !important;
      }

      .search-box {
        width: 190px;
        height: 38px;
        background: #151b25;
        border: 1px solid #29313e;
        border-radius: 20px;

        display: flex;
        align-items: center;

        padding: 0 14px;
      }

      .search-box i {
        color: #7d8796;
        margin-right: 8px;
      }

      .search-box input {
        width: 100%;
        border: none;
        outline: none;
        background: transparent;
        color: #ffffff;
        font-size: 13px;
      }

      .search-box input::placeholder {
        color: #737d8c;
      }

      .profile-icon {
        width: 38px;
        height: 38px;

        border-radius: 50%;

        background: #ff2638;

        display: flex;
        align-items: center;
        justify-content: center;

        color: #ffffff;
        text-decoration: none;
      }

      /* =====================================================
           MAIN
        ===================================================== */

      .confirmation-section {
        width: 100%;
        max-width: 760px;

        margin: 0 auto;

        padding: 60px 20px 70px;

        text-align: center;
      }

      /* =====================================================
           SUCCESS
        ===================================================== */

      .success-icon {
        width: 88px;
        height: 88px;

        margin: 0 auto 25px;

        border-radius: 50%;

        background: rgba(39, 194, 112, 0.1);

        border: 2px solid #27c270;

        color: #27c270;

        display: flex;
        align-items: center;
        justify-content: center;

        font-size: 38px;
      }

      .success-title {
        font-size: 34px;
        font-weight: 800;

        margin: 0 0 10px;
      }

      .success-text {
        color: #8f99a8;

        font-size: 14px;

        line-height: 1.6;

        margin: 0 auto;

        max-width: 520px;
      }

      /* =====================================================
           BOOKING ID
        ===================================================== */

      .booking-id-box {
        width: 100%;
        max-width: 380px;

        margin: 28px auto;

        padding: 15px 20px;

        background: #10151e;

        border: 1px solid #202936;

        border-radius: 10px;
      }

      .booking-id-label {
        color: #737e8d;

        font-size: 11px;

        text-transform: uppercase;

        letter-spacing: 1px;

        margin-bottom: 6px;
      }

      .booking-id {
        color: #ff2638;

        font-size: 20px;

        font-weight: 800;

        letter-spacing: 1px;
      }

      /* =====================================================
           BOOKING CARD
        ===================================================== */

      .booking-card {
        width: 100%;

        margin-top: 30px;

        background: #10151e;

        border: 1px solid #202936;

        border-radius: 14px;

        overflow: hidden;

        text-align: left;
      }

      .card-heading {
        padding: 20px 22px;

        border-bottom: 1px solid #202936;

        font-size: 18px;

        font-weight: 700;
      }

      .booking-body {
        padding: 22px;
      }

      .movie-name {
        color: #ffffff;

        font-size: 25px;

        font-weight: 800;

        margin-bottom: 6px;
      }

      .theatre-name {
        color: #ff5260;

        font-size: 14px;

        font-weight: 700;
      }

      /* =====================================================
           BOOKING DETAILS
        ===================================================== */

      .booking-details {
        margin-top: 20px;
      }

      .booking-row {
        display: flex;

        justify-content: space-between;

        align-items: center;

        gap: 20px;

        padding: 13px 0;

        border-bottom: 1px solid #202936;

        font-size: 14px;
      }

      .booking-row:last-child {
        border-bottom: none;
      }

      .row-label {
        color: #858f9e;
      }

      .row-value {
        color: #ffffff;

        font-weight: 600;

        text-align: right;
      }

      .seat-value {
        color: #ff5260;
      }

      /* =====================================================
           TOTAL
        ===================================================== */

      .total-box {
        margin-top: 20px;

        padding: 18px 20px;

        background: #171d27;

        border-radius: 8px;

        display: flex;

        justify-content: space-between;

        align-items: center;
      }

      .total-label {
        color: #ffffff;

        font-size: 16px;

        font-weight: 700;
      }

      .total-value {
        color: #ff2638;

        font-size: 23px;

        font-weight: 800;
      }

      /* =====================================================
           BUTTONS
        ===================================================== */

      .action-buttons {
        display: flex;

        gap: 12px;

        margin-top: 25px;
      }

      .action-btn {
        flex: 1;

        height: 46px;

        border-radius: 7px;

        display: flex;

        align-items: center;

        justify-content: center;

        text-decoration: none;

        font-size: 14px;

        font-weight: 700;

        transition: 0.3s;
      }

      .primary-btn {
        background: #ff2638;

        color: #ffffff;
      }

      .primary-btn:hover {
        background: #e91e30;

        color: #ffffff;
      }

      .secondary-btn {
        background: transparent;

        border: 1px solid #303946;

        color: #ffffff;
      }

      .secondary-btn:hover {
        background: #171d27;

        color: #ffffff;
      }

      /* =====================================================
           NOTE
        ===================================================== */

      .confirmation-note {
        color: #6e7887;

        font-size: 12px;

        line-height: 1.6;

        margin-top: 25px;
      }

      /* =====================================================
           MOVIEX FOOTER
        ===================================================== */

      .moviex-footer {
        background: #020b14;

        border-top: 1px solid #111b25;

        padding: 25px 0 10px;

        margin-top: 0;
      }

      .footer-grid {
        display: grid;

        grid-template-columns: 1.5fr 1fr 1.1fr 1fr;

        gap: 50px;
      }

      .footer-column h5 {
        color: #ffffff;

        font-size: 16px;

        font-weight: 700;

        margin-bottom: 18px;
      }

      .footer-logo {
        color: #ffffff;

        font-size: 27px;

        font-weight: 900;

        margin-bottom: 18px;
      }

      .footer-logo span {
        color: #ff2638;
      }

      .footer-description {
        color: #aeb8c5;

        font-size: 14px;

        line-height: 1.7;

        max-width: 250px;

        margin: 0;
      }

      .footer-links {
        display: flex;

        flex-direction: column;

        gap: 14px;
      }

      .footer-links a {
        color: #aeb8c5;

        text-decoration: none;

        font-size: 14px;

        transition: 0.3s;
      }

      .footer-links a:hover {
        color: #ffffff;
      }

      .footer-contact {
        display: flex;

        flex-direction: column;

        gap: 14px;
      }

      .footer-contact p {
        color: #aeb8c5;

        font-size: 14px;

        margin: 0;
      }

      .footer-support {
        display: flex;

        flex-direction: column;

        gap: 14px;
      }

      .footer-support a {
        color: #aeb8c5;

        text-decoration: none;

        font-size: 14px;

        transition: 0.3s;
      }

      .footer-support a:hover {
        color: #ffffff;
      }

      .footer-bottom {
        margin-top: 45px;
      }

      .footer-bottom p {
        color: #aeb8c5;

        font-size: 14px;

        margin: 0;
      }

      .footer-bottom .x {
        color: #ff2638;
      }

      /* =====================================================
           RESPONSIVE
        ===================================================== */

      @media (max-width: 991px) {
        .search-box {
          display: none;
        }
      }

      @media (max-width: 768px) {
        .footer-grid {
          grid-template-columns: 1fr 1fr;

          gap: 35px 25px;
        }

        .footer-bottom {
          margin-top: 35px;
        }
      }

      @media (max-width: 600px) {
        .confirmation-section {
          padding: 45px 15px 60px;
        }

        .success-title {
          font-size: 28px;
        }

        .success-icon {
          width: 75px;
          height: 75px;

          font-size: 32px;
        }

        .booking-row {
          font-size: 13px;
        }

        .action-buttons {
          flex-direction: column;
        }
      }

      @media (max-width: 500px) {
        .footer-grid {
          grid-template-columns: 1fr;

          gap: 28px;
        }

        .footer-description {
          max-width: 100%;
        }
      }
    </style>
  </head>

  <body>
    <!-- =====================================================
         HEADER
    ===================================================== -->

    <header class="moviex-header">
      <div class="container">
        <nav class="navbar navbar-expand-lg">
          <a href="home_page.py" class="logo"> MOVIEX </a>

          <button
            class="navbar-toggler bg-dark"
            type="button"
            data-bs-toggle="collapse"
            data-bs-target="#movieNav">
            <i class="fa-solid fa-bars text-white"></i>
          </button>

          <div class="collapse navbar-collapse" id="movieNav">
            <ul class="navbar-nav mx-auto">
              <li class="nav-item">
                <a class="nav-link" href="home_page.py"> Home </a>
              </li>

              <li class="nav-item">
                <a class="nav-link" href="movie_page.py"> Movies </a>
              </li>

              <li class="nav-item">
                <a class="nav-link" href="theatre.py" class="active"> Theatres </a>
              </li>

              <li class="nav-item">
                <a class="nav-link" href="dashboard.py"> Dashboard </a>
              </li>

              <li class="nav-item">
                <a class="nav-link" href="contact.py"> Contact </a>
              </li>
            </ul>



              <a href="profile.py" class="profile-icon">
                <i class="fa-solid fa-user"></i>
              </a>
            </div>
          </div>
        </nav>
      </div>
    </header>

    <!-- =====================================================
         MAIN
    ===================================================== -->

    <main class="confirmation-section">
      <!-- SUCCESS ICON -->

      <div class="success-icon">
        <i class="fa-solid fa-check"></i>
      </div>

      <h1 class="success-title">Booking Confirmed!</h1>

      <p class="success-text">
        Your movie tickets have been successfully booked. Keep your booking ID
        for future reference.
      </p>

      <!-- BOOKING ID -->

      <div class="booking-id-box">
        <div class="booking-id-label">Booking ID</div>

       <div class="booking-id">{{BOOKING_ID}}</div>
      </div>

      <!-- =================================================
             BOOKING DETAILS
        ================================================= -->

      <div class="booking-card">
        <div class="card-heading">Your Booking</div>

        <div class="booking-body">
          <div class="movie-name">{{MOVIE}}</div>

          <div class="theatre-name">{{THEATRE}}</div>

          <div class="booking-details">
            <div class="booking-row">
              <span class="row-label"> Date </span>

              <span class="row-value">{{DATE}}</span>
            </div>

            <div class="booking-row">
              <span class="row-label"> Show Time </span>

            <span class="row-value">{{TIME}}</span>
            </div>

            <div class="booking-row">
              <span class="row-label"> Screen </span>

              <span class="row-value">{{SCREEN}}</span>
            </div>

            <div class="booking-row">
              <span class="row-label"> Seats </span>

              <span class="row-value seat-value">{{SEATS}}</span>
            </div>

            <div class="booking-row">
              <span class="row-label"> Number of Tickets </span>

              <span class="row-value">{{TICKETS}}</span>
            </div>
          </div>

          <!-- TOTAL -->

          <div class="total-box">
            <span class="total-label"> Total Paid </span>

            <span class="total-value">Rs. {{TOTAL}}</span>
          </div>
        </div>
      </div>

      <!-- =================================================
             BUTTONS
        ================================================= -->

      <div class="action-buttons">
        <a href="dashboard.html" class="action-btn primary-btn">
          <i class="fa-solid fa-ticket me-2"></i>

          View My Bookings
        </a>

        <a href="theatre.html" class="action-btn secondary-btn">
          <i class="fa-solid fa-house me-2"></i>

          Back to Home
        </a>
      </div>

      <div class="confirmation-note">
        <i class="fa-solid fa-circle-info"></i>

        Please show your booking details at the theatre when required.
      </div>
    </main>

    <!-- =====================================================
         FOOTER
    ===================================================== -->

    <footer class="moviex-footer">
      <div class="container">
        <div class="footer-grid">
          <!-- MOVIEX -->

          <div class="footer-column">
            <div class="footer-logo">MOVIE<span>X</span></div>

            <p class="footer-description">
              Book tickets for the latest movies at our favourite theatres
            </p>
          </div>

          <!-- QUICK LINKS -->

          <div class="footer-column">
            <h5>Quick Links</h5>

            <div class="footer-links">
              <a href="home-page.py"> Home </a>

              <a href="movies.html"> Movies </a>

              <a href="theatres.html"> Theatres </a>

              <a href="#"> Offers </a>
            </div>
          </div>

          <!-- CONTACT US -->

          <div class="footer-column">
            <h5>Contact Us</h5>

            <div class="footer-contact">
              <p>9597478053</p>

              <p>hariniharini5456@gmail.com</p>

              <p>Coimbatore</p>
            </div>
          </div>

          <!-- SUPPORT -->

          <div class="footer-column">
            <h5>Support</h5>

            <div class="footer-support">
              <a href="#"> Help Center </a>

              <a href="#"> Terms &amp; Conditions </a>

              <a href="#"> Privacy Policy </a>
            </div>
          </div>
        </div>

        <!-- COPYRIGHT -->

        <div class="footer-bottom">
          <p>
            © 2026 Movie
            <span class="x">X</span>, All rights reserved
          </p>
        </div>
      </div>
    </footer>


  </body>
</html>
"""
for key, value in replacements.items():
    page = page.replace(key, value)

print(page)


#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql
import html as html_module
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

# GET SHOW ID
show_id = form.getfirst("show_id", "")

if not show_id.isdigit():
    print("<h3>Invalid show selection</h3>")
    con.close()
    raise SystemExit

# FETCH SHOW + MOVIE + THEATRE
cur.execute("""
    SELECT
        ms.show_id,
        ms.screen_name,
        ms.show_date,
        ms.show_time,
        ms.ticket_price,
        ms.total_seats,
        mr.movie_title,
        th.theatre_name,
        th.city,
        th.area
    FROM movieshow ms
    INNER JOIN movie_reg mr
        ON ms.movie_id = mr.id
    INNER JOIN add_theatres th
        ON ms.theatre_id = th.theatre_id
    WHERE ms.show_id = %s
""", (int(show_id),))

show_data = cur.fetchone()

if not show_data:
    print("<h3>Selected show not found</h3>")
    con.close()
    raise SystemExit

(
    show_id, screen_name, show_date, show_time,
    ticket_price, total_seats, movie_title,
    theatre_name, city, area
) = show_data

# FETCH BOOKED SEATS
cur.execute("""
    SELECT seat_number
    FROM booked_seats
    WHERE show_id = %s
      AND booking_status = 'Booked'
""", (show_id,))

booked_seats = {row[0] for row in cur.fetchall()}

# FORMAT DATE AND TIME
show_date_text = show_date.strftime("%A, %d %B %Y")

if hasattr(show_time, "strftime"):
    show_time_text = show_time.strftime("%I:%M %p")
else:
    show_time_text = str(show_time)

# GENERATE SEATS
def get_row_label(number):
    label = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        label = chr(65 + remainder) + label
    return label

seat_html = ""

seats_per_row = 8

for index in range(int(total_seats)):

    row_number = (index // seats_per_row) + 1
    seat_column = (index % seats_per_row) + 1

    row_name = get_row_label(row_number)
    seat_number = row_name + str(seat_column)

    if seat_column == 1:
        seat_html += f'<div class="seat-row">'
        seat_html += f'<span class="row-label">{row_name}</span>'

    if seat_column == 5:
        seat_html += '<span class="seat-gap"></span>'

    if seat_number in booked_seats:
        seat_html += f'''
        <button type="button"
            class="seat occupied"
            data-seat="{seat_number}"
            disabled>{seat_number}</button>
        '''
    else:
        seat_html += f'''
        <button type="button"
            class="seat"
            data-seat="{seat_number}"
            onclick="selectSeat(this)">{seat_number}</button>
        '''

    if seat_column == seats_per_row or index == int(total_seats) - 1:
        seat_html += '</div>'

# SAFE HTML VALUES
replacements = {
    "{{MOVIE_TITLE}}": movie_title,
    "{{THEATRE_NAME}}": theatre_name,
    "{{AREA}}": area or "",
    "{{CITY}}": city,
    "{{SHOW_DATE}}": show_date_text,
    "{{SHOW_TIME}}": show_time_text,
    "{{SCREEN_NAME}}": screen_name,
}



html = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />

    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <title>MovieX - Select Seats</title>

    <!-- Bootstrap -->
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
      rel="stylesheet" />

    <!-- Font Awesome -->
    <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" />

    <style>
      /* =========================================
           GLOBAL
        ========================================= */

      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      body {
        background: #020b14;
        color: #ffffff;
        font-family: Arial, Helvetica, sans-serif;
        min-height: 100vh;
        overflow-x: hidden;
      }

      a {
        text-decoration: none;
      }

      /* =========================================
           HEADER
        ========================================= */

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
        color: #ffffff;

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
        color: #ffffff;

        border: 1px solid #29465d;
      }

      .profile-btn {
        color: #ffffff;

        background: #ff2638;
      }

      .search-btn:hover {
        color: #ff2638;

        border-color: #ff2638;
      }

      /* =========================================
           PAGE
        ========================================= */

      .page-container {
        width: 90%;

        max-width: 1250px;

        margin: auto;

        padding: 28px 0 50px;
      }

      /* =========================================
           BACK BUTTON
        ========================================= */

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

        margin-bottom: 25px;
      }

      .back-btn:hover {
        color: #ffffff;

        background: #ff2638;

        border-color: #ff2638;
      }

      /* =========================================
           BOOKING HEADER
        ========================================= */

      .booking-header {
        background: #061522;

        border: 1px solid #1b3a52;

        border-radius: 13px;

        padding: 20px 24px;

        display: flex;

        align-items: center;

        justify-content: space-between;

        gap: 20px;

        margin-bottom: 28px;
      }

      .movie-info h1 {
        font-size: 25px;

        font-weight: 700;

        margin-bottom: 8px;
      }

      .movie-info p {
        color: #aeb9c2;

        font-size: 14px;

        margin: 0 0 5px;
      }

      .movie-info i {
        color: #ff2638;

        margin-right: 6px;
      }

      .show-info {
        text-align: right;
      }

      .show-info .time {
        font-size: 22px;

        font-weight: 700;

        color: #ffffff;

        margin-bottom: 5px;
      }

      .show-info .screen {
        color: #aeb9c2;

        font-size: 13px;
      }

      /* =========================================
           MAIN BOOKING AREA
        ========================================= */

      .booking-layout {
        display: grid;

        grid-template-columns: minmax(0, 1fr) 320px;

        gap: 25px;

        align-items: start;
      }

      /* =========================================
           SEAT PANEL
        ========================================= */

      .seat-panel {
        background: #061522;

        border: 1px solid #1b3a52;

        border-radius: 13px;

        padding: 28px;

        overflow: hidden;
      }

      .panel-title {
        font-size: 20px;

        font-weight: 700;

        margin-bottom: 25px;
      }

      /* =========================================
           SCREEN
        ========================================= */

      .screen-area {
        width: 70%;

        margin: 0 auto 38px;

        text-align: center;
      }

      .screen {
        height: 7px;

        width: 100%;

        background: #ffffff;

        border-radius: 100%;

        box-shadow: 0 5px 18px rgba(255, 255, 255, 0.35);

        margin-bottom: 12px;
      }

      .screen-text {
        color: #7e8d99;

        font-size: 11px;

        letter-spacing: 2px;

        text-transform: uppercase;
      }

      /* =========================================
           SEAT AREA
        ========================================= */

      .seat-area {
        width: 100%;

        overflow-x: auto;

        padding-bottom: 10px;
      }

      .seat-area::-webkit-scrollbar {
        height: 5px;
      }

      .seat-area::-webkit-scrollbar-thumb {
        background: #29465d;

        border-radius: 5px;
      }

      .seat-map {
        min-width: 550px;

        display: flex;

        flex-direction: column;

        align-items: center;

        gap: 13px;
      }

      .seat-row {
        display: flex;

        align-items: center;

        gap: 8px;
      }

      .row-label {
        width: 22px;

        color: #7f8d98;

        font-size: 12px;

        text-align: center;

        font-weight: 700;

        margin-right: 8px;
      }

      .seat {
        width: 31px;

        height: 28px;

        border-radius: 6px 6px 3px 3px;

        border: 1px solid #496277;

        background: #12283a;

        color: #aab7c2;

        cursor: pointer;

        font-size: 9px;

        font-weight: 700;

        transition: 0.2s;

        display: flex;

        align-items: center;

        justify-content: center;
      }

      .seat:hover:not(.occupied) {
        border-color: #ff2638;

        transform: translateY(-2px);
      }

      .seat.selected {
        background: #ff2638;

        border-color: #ff2638;

        color: #ffffff;

        box-shadow: 0 4px 10px rgba(255, 38, 56, 0.25);
      }

      .seat.occupied {
        background: #29343d;

        border-color: #29343d;

        color: #606b73;

        cursor: not-allowed;

        opacity: 0.7;
      }

      .seat-gap {
        width: 18px;
      }

      /* =========================================
           SEAT LEGEND
        ========================================= */

      .legend {
        display: flex;

        justify-content: center;

        align-items: center;

        flex-wrap: wrap;

        gap: 25px;

        margin-top: 35px;

        padding-top: 22px;

        border-top: 1px solid #193246;
      }

      .legend-item {
        display: flex;

        align-items: center;

        gap: 7px;

        color: #aab6c0;

        font-size: 12px;
      }

      .legend-box {
        width: 20px;

        height: 18px;

        border-radius: 4px;

        border: 1px solid #496277;

        background: #12283a;
      }

      .legend-box.selected {
        background: #ff2638;

        border-color: #ff2638;
      }

      .legend-box.occupied {
        background: #29343d;

        border-color: #29343d;
      }

      /* =========================================
           SUMMARY
        ========================================= */

      .summary-card {
        background: #061522;

        border: 1px solid #1b3a52;

        border-radius: 13px;

        padding: 24px;

        position: sticky;

        top: 95px;
      }

      .summary-title {
        font-size: 20px;

        font-weight: 700;

        margin-bottom: 22px;
      }

      .summary-movie {
        padding-bottom: 18px;

        border-bottom: 1px solid #193246;

        margin-bottom: 18px;
      }

      .summary-movie h3 {
        font-size: 18px;

        margin-bottom: 7px;
      }

      .summary-movie p {
        color: #aab6c0;

        font-size: 13px;

        margin: 4px 0;
      }

      .summary-movie i {
        color: #ff2638;

        width: 17px;
      }

      .summary-row {
        display: flex;

        align-items: center;

        justify-content: space-between;

        margin-bottom: 13px;

        font-size: 14px;
      }

      .summary-row .label {
        color: #9caab5;
      }

      .summary-row .value {
        color: #ffffff;

        font-weight: 600;

        text-align: right;

        max-width: 160px;

        word-break: break-word;
      }

      .selected-seats {
        min-height: 20px;
      }

      .price-section {
        border-top: 1px solid #193246;

        margin-top: 18px;

        padding-top: 18px;
      }

      .price-row {
        display: flex;

        justify-content: space-between;

        margin-bottom: 10px;

        color: #aab6c0;

        font-size: 13px;
      }

      .price-row.total {
        color: #ffffff;

        font-size: 19px;

        font-weight: 700;

        margin-top: 15px;

        padding-top: 15px;

        border-top: 1px solid #193246;
      }

      .continue-btn {
        width: 100%;

        height: 48px;

        margin-top: 20px;

        border: none;

        border-radius: 8px;

        background: #ff2638;

        color: #ffffff;

        font-size: 15px;

        font-weight: 700;

        cursor: pointer;

        transition: 0.3s;
      }

      .continue-btn:hover {
        background: #e91e30;

        transform: translateY(-1px);
      }

      .continue-btn i {
        margin-left: 7px;
      }

      .continue-btn:disabled {
        background: #263641;

        color: #687781;

        cursor: not-allowed;

        transform: none;
      }

      /* =========================================
           FOOTER
        ========================================= */

      .moviex-footer {
        border-top: 1px solid #203a50;

        background: #020b14;

        padding: 35px 7% 20px;

        margin-top: 20px;
      }

      .footer-grid {
        display: grid;

        grid-template-columns: 1.4fr 1fr 1.1fr 1fr;

        gap: 50px;
      }

      .footer-logo {
        font-size: 25px;

        font-weight: 800;

        margin-bottom: 12px;
      }

      .footer-logo span {
        color: #ff2638;
      }

      .footer-description {
        color: #aab4bd;

        font-size: 14px;

        line-height: 1.6;

        max-width: 230px;
      }

      .footer-title {
        font-size: 16px;

        font-weight: 700;

        margin-bottom: 14px;
      }

      .footer-links {
        list-style: none;

        padding: 0;

        margin: 0;
      }

      .footer-links li {
        margin-bottom: 9px;
      }

      .footer-links a {
        color: #aab4bd;

        font-size: 14px;
      }

      .footer-links a:hover {
        color: #ff2638;
      }

      .contact-item {
        color: #aab4bd;

        font-size: 14px;

        margin-bottom: 9px;
      }

      .footer-bottom {
        margin-top: 30px;

        color: #aab4bd;

        font-size: 14px;
      }

      .footer-bottom span {
        color: #ff2638;
      }

      /* =========================================
           MOBILE
        ========================================= */

      @media (max-width: 900px) {
        .booking-layout {
          grid-template-columns: 1fr;
        }

        .summary-card {
          position: static;
        }
      }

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

        .page-container {
          width: 92%;

          padding-top: 20px;
        }

        .booking-header {
          padding: 17px;

          align-items: flex-start;

          flex-direction: column;

          gap: 14px;
        }

        .movie-info h1 {
          font-size: 21px;
        }

        .show-info {
          text-align: left;
        }

        .show-info .time {
          font-size: 18px;
        }

        .seat-panel {
          padding: 18px 12px;
        }

        .panel-title {
          font-size: 18px;

          margin-left: 5px;
        }

        .screen-area {
          width: 80%;

          margin-bottom: 30px;
        }

        .seat-map {
          min-width: 470px;

          gap: 10px;
        }

        .seat-row {
          gap: 6px;
        }

        .seat {
          width: 27px;

          height: 25px;

          font-size: 8px;
        }

        .row-label {
          width: 18px;

          margin-right: 5px;
        }

        .seat-gap {
          width: 13px;
        }

        .legend {
          gap: 15px;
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
        .booking-header {
          border-radius: 10px;
        }

        .seat-panel {
          padding: 17px 8px;
        }

        .seat-map {
          min-width: 440px;
        }

        .seat {
          width: 25px;

          height: 23px;

          font-size: 7px;
        }

        .legend-item {
          font-size: 11px;
        }
      }
      .booking-layout {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 320px;
    gap: 25px;
    align-items: stretch;
}

.summary-card {
    height: fit-content;
    position: sticky;
    top: 95px;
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
    </style>
  </head>

  <body>
    <!-- =========================================
         HEADER
    ========================================= -->

    <header class="moviex-header">
      <a href="home_page.py" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py"> Home </a>

        <a href="movie_page.py"> Movies </a>
        <a href="my_bookings.py">My Bookings</a>
        <a href="contact.py"> Contact </a>
      </nav>



        <a href="profile.py" class="profile-btn">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>

    <!-- =========================================
         MAIN
    ========================================= -->

  
<div class="booking-layout">

    <!-- SEAT SELECTION -->
    <section class="seat-panel">

        <h2 class="panel-title">Select Your Seats</h2>

        <div class="screen-area">
            <div class="screen"></div>
            <div class="screen-text">SCREEN</div>
        </div>

        <div class="seat-area">
            <div class="seat-map">
                {{SEAT_HTML}}
            </div>
        </div>

        <div class="legend">
            <div class="legend-item">
                <span class="legend-box"></span>
                Available
            </div>

            <div class="legend-item">
                <span class="legend-box selected"></span>
                Selected
            </div>

            <div class="legend-item">
                <span class="legend-box occupied"></span>
                Occupied
            </div>
        </div>

    </section>

    <!-- BOOKING SUMMARY -->
    <aside class="summary-card">

        <h2 class="summary-title">Booking Summary</h2>

        <div class="summary-movie">
            <h3>{{MOVIE_TITLE}}</h3>
            <p>{{THEATRE_NAME}}</p>
            <p>{{SHOW_DATE}}</p>
            <p>{{SHOW_TIME}}</p>
        </div>

        <div class="summary-row">
            <span class="label">Seats</span>
            <span class="value" id="selectedSeats">None</span>
        </div>

        <div class="summary-row">
            <span class="label">Tickets</span>
            <span class="value" id="ticketCount">0</span>
        </div>

        <div class="price-section">

            <div class="price-row">
                <span>Ticket Price</span>
                <span id="ticketPrice">Rs. 0</span>
            </div>

            <div class="price-row">
                <span>Convenience Fee</span>
                <span id="convenienceFee">Rs. 0</span>
            </div>

            <div class="price-row total">
                <span>Total</span>
                <span id="totalPrice">Rs. 0</span>
            </div>

        </div>

        <button class="continue-btn"
                id="continueBtn"
                onclick="continueBooking()"
                disabled>
            Continue <i class="fa-solid fa-arrow-right"></i>
        </button>

    </aside>

</div>

 

    <!-- =========================================
         JAVASCRIPT
    ========================================= -->

    <script>
      /* =====================================
           SETTINGS
        ===================================== */

     const TICKET_PRICE = {{TICKET_PRICE}};
      const CONVENIENCE_FEE = 20;

      const MAX_SEATS = 8;

      let selectedSeats = [];

      /* =====================================
           SELECT SEAT
        ===================================== */

      function selectSeat(button) {
        if (button.classList.contains("occupied")) {
          return;
        }

        const seatNumber = button.getAttribute("data-seat");

        /* REMOVE SEAT */

        if (button.classList.contains("selected")) {
          button.classList.remove("selected");

          selectedSeats = selectedSeats.filter(function (seat) {
            return seat !== seatNumber;
          });
        } else {

        /* ADD SEAT */
          if (selectedSeats.length >= MAX_SEATS) {
            alert("You can select maximum 8 seats.");

            return;
          }

          button.classList.add("selected");

          selectedSeats.push(seatNumber);
        }

        updateSummary();
      }

      /* =====================================
           UPDATE SUMMARY
        ===================================== */

      function updateSummary() {
        const seatDisplay = document.getElementById("selectedSeats");

        const ticketCount = document.getElementById("ticketCount");

        const ticketPrice = document.getElementById("ticketPrice");

        const convenienceFee = document.getElementById("convenienceFee");

        const totalPrice = document.getElementById("totalPrice");

        const continueBtn = document.getElementById("continueBtn");

        /* SEATS */

        if (selectedSeats.length === 0) {
          seatDisplay.textContent = "None";
        } else {
          seatDisplay.textContent = selectedSeats.join(", ");
        }

        /* COUNT */

        const count = selectedSeats.length;

        ticketCount.textContent = count;

        /* PRICE */

        const tickets = count * TICKET_PRICE;

        const fee = count > 0 ? CONVENIENCE_FEE : 0;

        const total = tickets + fee;

       ticketPrice.textContent = "Rs. " + tickets;
convenienceFee.textContent = "Rs. " + fee;
totalPrice.textContent = "Rs. " + total;

        /* CONTINUE BUTTON */

        continueBtn.disabled = count === 0;
      }

      /* =====================================
           CONTINUE
        ===================================== */

  function continueBooking() {
    if (selectedSeats.length === 0) {
        return;
    }

    const seats = encodeURIComponent(selectedSeats.join(","));

    const url = "summary.py?show_id={{SHOW_ID}}" +
                "&seats=" + seats;

    window.location.href = url;
}
    </script>
    
    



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
"""
# INSERT DYNAMIC SEATS
html = html.replace("{{SEAT_HTML}}", seat_html)

# INSERT DYNAMIC VALUES
replacements.update({
    "{{TICKET_PRICE}}": str(float(ticket_price)),
    "{{SHOW_ID}}": str(show_id)
})

for key, value in replacements.items():

    html = html.replace(
        key,
        html_module.escape(str(value))
    )

print(html)

con.close()
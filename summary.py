#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import sys
import cgi
import pymysql
import html
import os
import secrets
from http.cookies import SimpleCookie
from typing import Any, Dict
sys.stdout.reconfigure(encoding="utf-8")
from pymysql.cursors import DictCursor
print("Content-Type: text/html; charset=UTF-8")
print()


# ==========================================
# DATABASE CONNECTION
# ==========================================

con = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="theatre",
    charset="utf8mb4",
    autocommit=False
)

cur = con.cursor(cursor=pymysql.cursors.DictCursor)


# ==========================================
# GET LOGGED-IN USER ID FROM COOKIE
# ==========================================

cookie = SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))

user_id = None

if "moviex_user_id" in cookie:
    try:
        user_id = int(cookie["moviex_user_id"].value)
    except (ValueError, TypeError):
        user_id = None


# ==========================================
# GET FORM DETAILS
# ==========================================

form = cgi.FieldStorage()

show_id = form.getfirst("show_id", "").strip()
seats_input = form.getfirst("seats", "").strip()
confirm_booking = form.getfirst("confirm_booking", "").strip()
payment_method = form.getfirst("payment_method", "UPI").strip()


# ==========================================
# VALIDATE BOOKING DETAILS
# ==========================================

try:

    show_id = int(show_id)

    selected_seats = [
        seat.strip().upper()
        for seat in seats_input.split(",")
        if seat.strip()
    ]

    if not selected_seats:
        raise ValueError("No seats selected")

    if len(selected_seats) > 8:
        raise ValueError("Maximum 8 seats allowed")

    if len(selected_seats) != len(set(selected_seats)):
        raise ValueError("Duplicate seats selected")

except (ValueError, TypeError):

    print("""
    <html>
    <body style="background:#000;color:white;font-family:Arial;padding:40px">
    <h2 style="color:#ff2638">Invalid Booking Details</h2>
    <p>Please select your seats again.</p>
    <button onclick="history.back()">Go Back</button>
    </body>
    </html>
    """)

    cur.close()
    con.close()
    raise SystemExit


# ==========================================
# FETCH SHOW AND MOVIE DETAILS
# ==========================================

query = """
SELECT
    ms.show_id,
    ms.movie_id,
    ms.theatre_id,
    ms.screen_name,
    ms.show_date,
    ms.show_time,
    ms.ticket_price,
    mr.movie_title,
    mr.movie_poster,
    mr.movie_description,
    th.theatre_name,
    th.city,
    th.area
FROM movieshow AS ms
INNER JOIN movie_reg AS mr
    ON ms.movie_id = mr.id
INNER JOIN add_theatres AS th
    ON ms.theatre_id = th.theatre_id
WHERE ms.show_id = %s
LIMIT 1
"""

cur.execute(query, (show_id,))
show: Dict[str, Any] = cur.fetchone()

if not show:

    print("""
    <html>
    <body style="background:#000;color:white;font-family:Arial;padding:40px">
    <h2>Show Not Found</h2>
    </body>
    </html>
    """)

    cur.close()
    con.close()
    raise SystemExit


# ==========================================
# CALCULATE PRICE
# ==========================================

movie_title = show["movie_title"]
theatre_name = show["theatre_name"]
city = show["city"]
area = show["area"]

show_date = str(show["show_date"])
show_time = str(show["show_time"])
screen_name = show["screen_name"]

movie_poster = show["movie_poster"] or ""
movie_description = show["movie_description"] or ""

ticket_price = float(show["ticket_price"])
ticket_count = len(selected_seats)

ticket_amount = ticket_price * ticket_count
convenience_fee = 20.00
total_amount = ticket_amount + convenience_fee


# ==========================================
# CONFIRM AND SAVE BOOKING
# ==========================================

if confirm_booking == "YES":

    if not user_id:

        print("""
        <script>
            alert("Please login before booking!");
            window.location.href = "user_l_og.py";
        </script>
        """)

        cur.close()
        con.close()
        raise SystemExit

    try:

        con.begin()

        # ==========================================
        # CHECK SELECTED SEATS AGAIN
        # ==========================================

        placeholders = ",".join(["%s"] * len(selected_seats))

        check_query = f"""
        SELECT seat_number
        FROM booked_seats
        WHERE show_id = %s
        AND booking_status = 'Booked'
        AND seat_number IN ({placeholders})
        FOR UPDATE
        """

        cur.execute(
            check_query,
            [show_id] + selected_seats
        )

        already_booked = cur.fetchall()

        if already_booked:

            con.rollback()

            unavailable = [
                row["seat_number"]
                for row in already_booked
            ]

            print("""
            <html>
            <body style="background:#000;color:white;font-family:Arial;padding:40px">
            <h2 style="color:#ff2638">Seats Already Booked!</h2>
            <p>Please go back and choose other seats.</p>
            """)

            print(
                "<h3>Unavailable seats: " +
                html.escape(", ".join(unavailable)) +
                "</h3>"
            )

            print("""
            <button onclick="history.back()"
            style="padding:12px 25px;background:#ff2638;color:white;border:0">
            Go Back
            </button>
            </body>
            </html>
            """)

            cur.close()
            con.close()
            raise SystemExit

        # ==========================================
        # CREATE BOOKING CODE
        # ==========================================

        booking_code = "MX" + secrets.token_hex(4).upper()

        # ==========================================
        # SAVE BOOKING WITH USER ID
        # ==========================================

        booking_insert = """
        INSERT INTO bookings (
            user_id,
            booking_code,
            show_id,
            ticket_count,
            ticket_price,
            convenience_fee,
            total_amount,
            payment_method,
            payment_status,
            booking_status,
            booked_at
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW()
        )
        """

        cur.execute(
            booking_insert,
            (
                user_id,
                booking_code,
                show_id,
                ticket_count,
                ticket_price,
                convenience_fee,
                total_amount,
                payment_method,
                "Demo Paid",
                "Confirmed"
            )
        )

        booking_id = cur.lastrowid

        # ==========================================
        # SAVE SELECTED SEATS
        # ==========================================

        for seat_number in selected_seats:

            seat_insert = """
            INSERT INTO booked_seats (
                show_id,
                seat_number,
                booking_status,
                booked_at
            )
            VALUES (%s, %s, %s, NOW())
            """

            cur.execute(
                seat_insert,
                (
                    show_id,
                    seat_number,
                    "Booked"
                )
            )

        # ==========================================
        # COMMIT BOOKING
        # ==========================================

        con.commit()

        # ==========================================
        # BOOKING CONFIRMATION PAGE
        # ==========================================

        print("""
        <!DOCTYPE html>
        <html>
        <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <title>MovieX Booking Confirmed</title>

        <style>
        body {
            background:#000;
            color:white;
            font-family:Arial;
            text-align:center;
            padding:50px 20px;
        }

        .box {
            max-width:550px;
            margin:auto;
            background:#07121d;
            border:1px solid #1b3043;
            border-radius:15px;
            padding:35px;
        }

        h1 { color:#28d17c; }

        .code {
            color:#ff2638;
            font-size:25px;
            font-weight:bold;
        }

        button {
            background:#ff2638;
            color:white;
            border:0;
            padding:14px 30px;
            border-radius:7px;
            cursor:pointer;
            margin:10px;
        }

        a { text-decoration:none; }
        </style>
        </head>

        <body>
        <div class="box">
        <h1>Booking Confirmed!</h1>
        <p>Your demo booking has been saved successfully.</p>
        """)

        print(
            "<h2>Booking Code: <span class='code'>" +
            html.escape(booking_code) +
            "</span></h2>"
        )

        print(
            "<h3>Movie: " +
            html.escape(movie_title) +
            "</h3>"
        )

        print(
            "<h3>Seats: " +
            html.escape(", ".join(selected_seats)) +
            "</h3>"
        )

        print(
            "<h3>Total: ₹" +
            format(total_amount, ".2f") +
            "</h3>"
        )

        print("""
        <br>

        <a href="my_bookings.py">
        <button>My Bookings</button>
        </a>

        <a href="home_page.py">
        <button>Back to Home</button>
        </a>

        </div>
        </body>
        </html>
        """)

        cur.close()
        con.close()
        raise SystemExit

    except SystemExit:
        raise

    except Exception as e:

        con.rollback()

        print("""
        <html>
        <body style="background:#000;color:white;font-family:Arial;padding:40px">
        <h2 style="color:#ff2638">Booking Could Not Be Saved</h2>
        <p>Please try again or choose different seats.</p>
        """)

        print(
            "<p style='color:red'>ERROR: " +
            html.escape(str(e)) +
            "</p>"
        )

        print("""
        </body>
        </html>
        """)

        cur.close()
        con.close()
        raise SystemExit


# ==========================================
# PAYMENT PAGE
# ==========================================

poster_path = "uploads/" + os.path.basename(movie_poster)
poster_path = html.escape(poster_path, quote=True)

movie_title = html.escape(str(movie_title))
theatre_name = html.escape(str(theatre_name))
city = html.escape(str(city))
area = html.escape(str(area))
show_date = html.escape(str(show_date))
show_time = html.escape(str(show_time))
screen_name = html.escape(str(screen_name))
movie_description = html.escape(str(movie_description))

seats_display = html.escape(", ".join(selected_seats))


print(f"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>MovieX - Payment</title>

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
rel="stylesheet">

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">

<style>

* {{
    box-sizing:border-box;
    font-family:Arial,Helvetica,sans-serif;
}}

body {{
    margin:0;
    background:#000;
    color:#fff;
}}

.moviex-header {{
    background:#020b14;
    padding:18px 6%;
    display:flex;
    justify-content:space-between;
    align-items:center;
    border-bottom:1px solid #173047;
}}

.logo {{
    color:white;
    font-size:30px;
    font-weight:800;
    text-decoration:none;
}}

.logo span {{color:#ff2638}}

.nav-menu {{
    display:flex;
    gap:30px;
}}

.nav-menu a {{
    color:white;
    text-decoration:none;
}}

.profile-icon {{
    color:white;
    background:#ff2638;
    border-radius:50%;
    padding:14px;
}}

.payment-section {{
    max-width:1100px;
    margin:auto;
    padding:35px 20px;
}}

.payment-grid {{
    display:grid;
    grid-template-columns:1fr 420px;
    gap:25px;
}}

.card-box {{
    background:#07121d;
    border:1px solid #1b3043;
    border-radius:14px;
    margin-bottom:20px;
    overflow:hidden;
}}

.card-title {{
    padding:20px;
    border-bottom:1px solid #1b3043;
    font-size:19px;
    font-weight:bold;
}}

.card-body {{padding:24px}}

.movie-info {{
    display:flex;
    gap:20px;
    padding-bottom:20px;
    border-bottom:1px solid #1b3043;
}}

.poster {{
    width:120px;
    height:170px;
    flex-shrink:0;
}}

.poster img {{
    width:100%;
    height:100%;
    object-fit:cover;
    border-radius:8px;
}}

.movie-name {{
    font-size:25px;
    font-weight:bold;
}}

.theatre-name {{
    color:#ff5260;
    font-weight:bold;
    margin-top:10px;
}}

.location,.movie-description {{
    color:#8995a4;
    font-size:13px;
    margin-top:10px;
}}

.detail-row,.price-row {{
    display:flex;
    justify-content:space-between;
    gap:15px;
    padding:14px 0;
    border-bottom:1px solid #142637;
}}

.detail-label,.price-label {{color:#8995a4}}

.detail-value,.price-value {{
    font-weight:bold;
    text-align:right;
}}

.seat-value {{color:#ff5260}}

.total-row {{
    display:flex;
    justify-content:space-between;
    padding-top:20px;
    margin-top:15px;
}}

.total-value {{
    color:#ff2638;
    font-size:25px;
    font-weight:bold;
}}

.method-heading {{
    font-size:18px;
    font-weight:bold;
    margin:25px 0 15px;
}}

.payment-method {{
    width:100%;
    background:#08131f;
    border:1px solid #263b4e;
    border-radius:9px;
    padding:15px;
    margin-bottom:10px;
    display:flex;
    align-items:center;
    gap:13px;
    cursor:pointer;
}}

.payment-method:hover {{border-color:#ff2638}}

.method-icon {{
    background:#142435;
    width:42px;
    height:42px;
    display:flex;
    align-items:center;
    justify-content:center;
    border-radius:8px;
}}

.method-text {{flex:1}}

.method-name {{font-weight:bold}}

.method-description {{
    color:#758293;
    font-size:12px;
    margin-top:5px;
}}

.payment-panel {{
    display:none;
    margin-top:20px;
    padding:20px;
    background:#08131f;
    border:1px solid #263b4e;
    border-radius:10px;
}}

.payment-panel.show {{display:block}}

.payment-panel input {{
    width:100%;
    height:45px;
    background:#050d15;
    border:1px solid #304355;
    border-radius:7px;
    color:white;
    padding:10px;
    margin:10px 0;
}}

.pay-button {{
    width:100%;
    padding:14px;
    background:#ff2638;
    color:white;
    border:0;
    border-radius:7px;
    font-weight:bold;
    cursor:pointer;
}}

.demo-note {{
    color:#ffbd66;
    font-size:12px;
    margin-top:15px;
}}

@media(max-width:900px) {{
    .payment-grid {{grid-template-columns:1fr}}
}}

@media(max-width:600px) {{
    .nav-menu {{display:none}}
    .movie-info {{flex-direction:column}}
}}

/* ================= MOVIEX FOOTER ================= */

.footer {{
    background: #080d18;
    padding: 60px 8% 25px;
    margin-top: 80px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    color: #ffffff;
}}

.footer-container {{
    display: grid;
    grid-template-columns: 1.5fr 1fr 1.3fr;
    gap: 50px;
    max-width: 1300px;
    margin: 0 auto;
}}

.footer-box {{
    min-width: 0;
}}

.footer-box h2 {{
    font-size: 34px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #ffffff;
    margin-bottom: 20px;
}}

.footer-box h2 span,
.footer-bottom span {{
    color: #ff2638;
}}

.footer-box h3 {{
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 25px;
    color: #ffffff;
}}

.footer-box p {{
    font-size: 15px;
    color: #aeb8c7;
    line-height: 1.8;
    margin-bottom: 14px;
}}

.footer-box a {{
    display: block;
    width: fit-content;
    color: #aeb8c7;
    text-decoration: none;
    font-size: 15px;
    margin-bottom: 15px;
    transition: 0.3s ease;
}}

.footer-box a:hover {{
    color: #ff2638;
    transform: translateX(5px);
}}

.footer-box p i {{
    color: #ff2638;
    width: 25px;
    margin-right: 8px;
    font-size: 16px;
}}

.footer-bottom {{
    max-width: 1300px;
    margin: 40px auto 0;
    padding-top: 22px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    text-align: center;
}}

.footer-bottom p {{
    color: #8994a5;
    font-size: 14px;
    margin: 0;
}}

@media (max-width: 768px) {{
    .footer {{
        padding: 45px 6% 25px;
    }}

    .footer-container {{
        grid-template-columns: repeat(2, 1fr);
        gap: 35px;
    }}

    .footer-box:first-child {{
        grid-column: 1 / -1;
    }}
}}

@media (max-width: 480px) {{
    .footer-container {{
        grid-template-columns: 1fr;
        gap: 30px;
    }}

    .footer-box:first-child {{
        grid-column: auto;
    }}

    .footer-box h2 {{
        font-size: 29px;
    }}

    .footer-box h3 {{
        font-size: 18px;
    }}

    .footer-bottom {{
        margin-top: 30px;
    }}
}}
.payment-section {{
    padding-bottom: 10px;
    margin-bottom: 0;
}}

.payment-grid {{
    margin-bottom: 0;
}}

.card-box {{
    margin-bottom: 15px;
}}

body {{
    margin-bottom: 0;
}}
.payment-section {{
    padding-top: 10px !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: auto !important;
    height: auto !important;
}}

.payment-grid {{
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}}

.card-box:last-child {{
    margin-bottom: 0 !important;
}}

.footer {{
    margin-top: 10px !important;
}}
</style>

</head>

<body>

<header class="moviex-header">

<a href="home_page.py" class="logo">MOVIE<span>X</span></a>

<nav class="nav-menu">
<a href="home_page.py">Home</a>
<a href="movie_page.py">Movies</a>
<a href="my_bookings.py">My Bookings</a>
<a href="contact.py">Contact</a>
</nav>

<a href="profile.py" class="profile-icon">
<i class="fa-solid fa-user"></i>
</a>

</header>

<main class="payment-section">

<h1>Payment</h1>

<p style="color:#8995a4">
Review your booking and choose your payment method.
</p>

<div class="payment-grid">

<div class="card-box">

<div class="card-title">
<i class="fa-solid fa-ticket"></i>
Booking Details
</div>

<div class="card-body">

<div class="movie-info">

<div class="poster">
<img src="{poster_path}" alt="Movie Poster">
</div>

<div>
<div class="movie-name">{movie_title}</div>
<div class="theatre-name">{theatre_name}</div>
<div class="location">{area}, {city}</div>
<div class="movie-description">{movie_description}</div>
</div>

</div>

<div class="detail-row">
<span class="detail-label">Show Date</span>
<span class="detail-value">{show_date}</span>
</div>

<div class="detail-row">
<span class="detail-label">Show Time</span>
<span class="detail-value">{show_time}</span>
</div>

<div class="detail-row">
<span class="detail-label">Screen</span>
<span class="detail-value">{screen_name}</span>
</div>

<div class="detail-row">
<span class="detail-label">Selected Seats</span>
<span class="detail-value seat-value">{seats_display}</span>
</div>

<div class="detail-row">
<span class="detail-label">Tickets</span>
<span class="detail-value">{ticket_count}</span>
</div>

</div>
</div>

<div class="card-box">

<div class="card-title">Payment Summary</div>

<div class="card-body">

<div class="price-row">
<span class="price-label">Ticket Price</span>
<span class="price-value">₹{ticket_amount:.2f}</span>
</div>

<div class="price-row">
<span class="price-label">Convenience Fee</span>
<span class="price-value">₹{convenience_fee:.2f}</span>
</div>

<div class="price-row">
<span class="price-label">Taxes</span>
<span class="price-value">₹0.00</span>
</div>

<div class="total-row">
<span>Total</span>
<span class="total-value">₹{total_amount:.2f}</span>
</div>

<div class="method-heading">Payment Method</div>

<div class="payment-method" onclick="showUPI()">
<div class="method-icon"><i class="fa-solid fa-qrcode"></i></div>
<div class="method-text">
<div class="method-name">UPI</div>
<div class="method-description">Enter your UPI ID</div>
</div>
<i class="fa-solid fa-chevron-right"></i>
</div>

<div class="payment-method" onclick="showCard()">
<div class="method-icon"><i class="fa-regular fa-credit-card"></i></div>
<div class="method-text">
<div class="method-name">Debit / Credit Card</div>
<div class="method-description">Demo card payment</div>
</div>
<i class="fa-solid fa-chevron-right"></i>
</div>

<div class="payment-panel" id="upiPanel">

<h4>UPI Payment</h4>

<input type="text" id="upiId" placeholder="example@upi">

<button class="pay-button" onclick="payWithUPI()">
Confirm Demo Payment ₹{total_amount:.2f}
</button>

</div>

<div class="payment-panel" id="cardPanel">

<h4>Debit / Credit Card</h4>

<input type="text" id="cardNumber" placeholder="Demo Card Number">

<input type="text" id="expiry" placeholder="MM/YY">

<input type="password" id="cvv" placeholder="CVV">

<button class="pay-button" onclick="payWithCard()">
Confirm Demo Payment ₹{total_amount:.2f}
</button>

</div>

<p class="demo-note">
Demo only. No real payment gateway is connected.
</p>

</div>
</div>

</div>

</main>


<form method="POST" action="summary.py" id="bookingForm">

<input type="hidden" name="show_id" value="{show_id}">

<input type="hidden" name="seats" value="{html.escape(','.join(selected_seats), quote=True)}">

<input type="hidden" name="confirm_booking" value="YES">

<input type="hidden" name="payment_method" id="paymentMethod" value="UPI">

</form>


<script>

function hidePanels() {{

    document.getElementById("upiPanel").classList.remove("show");

    document.getElementById("cardPanel").classList.remove("show");

}}

function showUPI() {{

    hidePanels();

    document.getElementById("upiPanel").classList.add("show");

}}

function showCard() {{

    hidePanels();

    document.getElementById("cardPanel").classList.add("show");

}}


// UPI DEMO PAYMENT

function payWithUPI() {{

    const upi = document.getElementById("upiId").value.trim();

    if (upi === "") {{

        alert("Please enter your UPI ID.");
        return;

    }}

    if (!/^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+$/.test(upi)) {{

        alert("Please enter a valid UPI ID.");
        return;

    }}

    if (!confirm("Confirm demo payment?")) {{

        return;

    }}

    document.getElementById("paymentMethod").value = "UPI";

    document.getElementById("bookingForm").submit();

}}


// CARD DEMO PAYMENT

function payWithCard() {{

    const card = document.getElementById("cardNumber").value.trim();

    const expiry = document.getElementById("expiry").value.trim();

    const cvv = document.getElementById("cvv").value.trim();

    if (card === "" || expiry === "" || cvv === "") {{

        alert("Please fill all card fields.");
        return;

    }}

    if (!confirm("Confirm demo payment?")) {{

        return;

    }}

    document.getElementById("paymentMethod").value = "Card";

    document.getElementById("bookingForm").submit();

}}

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
""")

cur.close()
con.close()
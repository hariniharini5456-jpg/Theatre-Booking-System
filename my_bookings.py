#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import cgi
import cgitb
import pymysql
import os
import sys
import html
from http.cookies import SimpleCookie
from pymysql.cursors import DictCursor

cgitb.enable()

sys.stdout.reconfigure(encoding="utf-8")

form = cgi.FieldStorage()

# LOGIN COOKIE
cookie = SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))

user_id = None

try:
    if "moviex_user_id" in cookie:
        user_id = int(cookie["moviex_user_id"].value)
except (ValueError, TypeError):
    user_id = None

# DATABASE CONNECTION
con = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="theatre",
    charset="utf8mb4"
)

cur = con.cursor(DictCursor)

# HTML HEADER
print("Content-Type: text/html; charset=UTF-8")
print()
# ==========================================
# LOGIN VALIDATION
# ==========================================

if user_id is None:

    print("""
    <script>
        alert("Please login first!");
        window.location.href = "user_l_og.py";
    </script>
    """)

    cur.close()
    con.close()
    raise SystemExit


# ==========================================
# FETCH USER PROFILE
# ==========================================

user_query = """
SELECT
    user_id,
    full_name,
    email,
    mobile
FROM userlogin
WHERE user_id = %s
"""

cur.execute(user_query, (user_id,))
user = cur.fetchone()


if not user:

    print("""
    <script>
        alert("User not found!");
        window.location.href = "user_l_og.py";
    </script>
    """)

    cur.close()
    con.close()
    raise SystemExit


# ==========================================
# USER DETAILS
# ==========================================

full_name = html.escape(str(user["full_name"] or ""))
email = html.escape(str(user["email"] or ""))
mobile = html.escape(str(user["mobile"] or ""))
# ==========================================
# HTML HEADER AND CSS
# ==========================================

print("""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
content="width=device-width, initial-scale=1.0">

<title>MovieX - My Bookings</title>

<link
href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
rel="stylesheet">

<link
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"
rel="stylesheet">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, Helvetica, sans-serif;
    background: #080a10;
    color: #ffffff;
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


/* ================= PAGE ================= */

.container-box {
    max-width: 1250px;
    margin: auto;
    padding: 45px 25px;
}

.page-title {
    font-size: 42px;
    font-weight: 900;
    margin-bottom: 12px;
    text-transform: uppercase;
}

.page-title span {
    color: #f32f46;
}

.subtitle {
    color: #a6a8b2;
    margin-bottom: 40px;
}

/* ================= PROFILE ================= */

.profile-card {
    background: #11141c;
    border: 1px solid #252832;
    border-radius: 14px;
    padding: 28px;
    margin-bottom: 45px;
}

.profile-card h3 {
    color: white;
    font-size: 26px;
    font-weight: bold;
    margin-bottom: 25px;
}

.profile-card h3 i {
    color: #f32f46;
}

.profile-item {
    padding: 16px;
    background: #191d27;
    border-radius: 8px;
    margin-bottom: 12px;
}

.profile-label {
    color: #9b9eaa;
    font-size: 13px;
    margin-bottom: 6px;
}

.profile-value {
    font-weight: bold;
    color: white;
    overflow-wrap: anywhere;
}

/* ================= BOOKING CARD ================= */

.booking-card {
    background: #11141c;
    border: 1px solid #292d38;
    border-radius: 14px;
    margin-bottom: 30px;
    overflow: hidden;
    transition: 0.3s;
}

.booking-card:hover {
    border-color: #f32f46;
    transform: translateY(-3px);
}

/* BOOKING HEADER */

.booking-header {
    padding: 20px 25px;
    background: #191d27;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    border-bottom: 1px solid #292d38;
}

.booking-code {
    color: #f32f46;
    font-weight: bold;
}

.status {
    color: #5bdf9c;
    font-weight: bold;
}

/* BOOKING CONTENT */

.booking-content {
    display: flex;
    gap: 30px;
    padding: 30px;
}

.poster {
    width: 190px;
    height: 280px;
    object-fit: cover;
    border-radius: 10px;
    background: #191d27;
    flex-shrink: 0;
}

.movie-details {
    flex: 1;
    min-width: 0;
}

.movie-title {
    font-size: 32px;
    font-weight: 900;
    text-transform: uppercase;
    margin-bottom: 15px;
}

.theatre {
    color: #f32f46;
    font-weight: bold;
    font-size: 17px;
}

.location {
    color: #a6a8b2;
    margin-bottom: 25px;
}

/* DETAILS GRID */

.details-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
}

.detail-box {
    background: #191d27;
    padding: 16px;
    border-radius: 9px;
    border: 1px solid #252832;
    min-width: 0;
}

.detail-label {
    font-size: 12px;
    color: #a6a8b2;
    margin-bottom: 8px;
}

.detail-value {
    font-weight: bold;
    color: white;
    overflow-wrap: anywhere;
}

.amount {
    color: #f32f46;
    font-size: 24px;
    font-weight: 900;
}

/* EMPTY BOOKINGS */

.empty-box {
    text-align: center;
    padding: 65px 25px;
    background: #11141c;
    border-radius: 15px;
    border: 1px solid #292d38;
}

.empty-box i {
    font-size: 50px;
    color: #f32f46;
    margin-bottom: 20px;
}

/* BUTTONS */

.btn-blue {
    display: inline-block;
    background: #f32f46;
    color: white;
    padding: 13px 25px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
    margin-top: 15px;
    transition: 0.3s;
}

.btn-blue:hover {
    background: #d91e35;
    color: white;
    transform: translateY(-2px);
}

/* ================= TABLET ================= */

@media (max-width: 900px) {
    .moviex-header {
        padding: 0 3%;
    }

    .nav-menu {
        gap: 18px;
    }

    .nav-menu a {
        font-size: 13px;
    }

    .logo {
        font-size: 25px;
    }
}

/* ================= MOBILE ================= */

@media (max-width: 700px) {
    .moviex-header {
        min-height: 65px;
        padding: 10px 12px;
        gap: 8px;
    }

    .logo {
        font-size: 19px;
    }

    .nav-menu {
        display: flex !important;
        align-items: center;
        justify-content: center;
        gap: 10px;
        flex: 1;
        min-width: 0;
    }

    .nav-menu a {
        display: inline-block !important;
        font-size: 11px;
        white-space: nowrap;
    }

    .profile-icon {
        width: 32px;
        height: 32px;
        font-size: 14px;
    }

    .container-box {
        padding: 30px 15px;
    }

    .page-title {
        font-size: 30px;
    }

    .booking-content {
        flex-direction: column;
        padding: 20px;
    }

    .poster {
        width: 160px;
        height: 230px;
    }

    .movie-title {
        font-size: 25px;
    }

    .details-grid {
        grid-template-columns: 1fr;
    }
}

/* VERY SMALL MOBILE */

@media (max-width: 380px) {
    .moviex-header {
        padding: 8px;
        gap: 5px;
    }

    .logo {
        font-size: 16px;
    }

    .nav-menu {
        gap: 6px;
    }

    .nav-menu a {
        font-size: 10px;
    }

    .profile-icon {
        width: 28px;
        height: 28px;
    }
}
/* ACTIVE NAV LINK */

.nav-menu a.active {
    color: #f32f46;
}

.nav-menu a.active::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: -24px;
    width: 100%;
    height: 4px;
    background: #f32f46;
    border-radius: 5px;
}

/* ANIMATED HOVER UNDERLINE */

.nav-menu a::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: -24px;
    width: 0;
    height: 4px;
    background: #f32f46;
    border-radius: 5px;
    transition: width 0.3s ease;
}

.nav-menu a:hover::after {
    width: 100%;
}

.nav-menu a.active::after {
    width: 100%;
}
</style>

</head>

<body>
   <header class="moviex-header">
      <a href="movie.html" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py" > Home </a>

        <a href="movie_page.py"> Movies </a>

    

        <a href="my_bookings.py"  class="active"> My Bookings </a>

        <a href="contact.py"> Contact </a>
      </nav>



        <a href="profile.py" class="profile-icon">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>
<div class="container-box">

    <h1 class="page-title">
        MY <span>BOOKINGS</span>
    </h1>

    <p class="subtitle">
        Your movie tickets and booking history
    </p>
""")
# ==========================================
# FETCH USER PROFILE
# ==========================================

cur.execute("""
    SELECT
        user_id,
        full_name,
        email,
        mobile
    FROM userlogin
    WHERE user_id = %s
""", (user_id,))

user = cur.fetchone()

if not user:

    print("""
    <div class="empty-box">
        <h2>User Not Found</h2>
        <p>Please login again to continue.</p>
        <a href="user_l_og.py" class="btn-blue">Login</a>
    </div>
    """)

    cur.close()
    con.close()

    raise SystemExit


# ==========================================
# DISPLAY USER PROFILE
# ==========================================

full_name = html.escape(str(user.get("full_name") or ""))
email = html.escape(str(user.get("email") or ""))
mobile = html.escape(str(user.get("mobile") or ""))

print("""
<div class="profile-card">

    <h3>
        <i class="fa-solid fa-user-circle"></i>
        My Profile
    </h3>

    <div class="profile-item">
        <div class="profile-label">Full Name</div>
        <div class="profile-value">
""")

print(full_name)

print("""
        </div>
    </div>

    <div class="profile-item">
        <div class="profile-label">Email Address</div>
        <div class="profile-value">
""")

print(email)

print("""
        </div>
    </div>

    <div class="profile-item">
        <div class="profile-label">Mobile Number</div>
        <div class="profile-value">
""")

print(mobile)

print("""
        </div>
    </div>

</div>

<h2 style="margin-bottom:25px;">
    <i class="fa-solid fa-ticket" style="color:#1685ff;"></i>
    Booking History
</h2>
""")


# ==========================================
# FETCH LOGGED-IN USER BOOKINGS
# ==========================================

booking_query = """
SELECT
    b.booking_id,
    b.booking_code,
    b.show_id,
    b.ticket_count,
    b.ticket_price,
    b.convenience_fee,
    b.total_amount,
    b.payment_method,
    b.payment_status,
    b.booking_status,
    b.booked_at,

    ms.show_date,
    ms.show_time,
    ms.screen_name,

    mr.movie_title,
    mr.movie_poster,
    mr.movie_description,

    th.theatre_name,
    th.city,
    th.area

FROM bookings AS b

INNER JOIN movieshow AS ms
    ON b.show_id = ms.show_id

INNER JOIN movie_reg AS mr
    ON ms.movie_id = mr.id

INNER JOIN add_theatres AS th
    ON ms.theatre_id = th.theatre_id

WHERE b.user_id = %s

ORDER BY b.booked_at DESC
"""

cur.execute(booking_query, (user_id,))

bookings = cur.fetchall()
# ==========================================
# DISPLAY BOOKING CARDS
# ==========================================

if bookings:

    for row in bookings:

        booking_code = html.escape(str(row.get("booking_code") or ""))
        movie_title = html.escape(str(row.get("movie_title") or "Movie"))

        movie_poster = str(row.get("movie_poster") or "").strip()

        if movie_poster:
            movie_poster = "http://localhost/theatre/uploads/" + movie_poster

        movie_poster = html.escape(movie_poster, quote=True)

        if not movie_poster:
            movie_poster = "https://placehold.co/300x450/10253b/ffffff?text=MovieX"

        if not movie_poster:
            movie_poster = "https://placehold.co/300x450/10253b/ffffff?text=MovieX"

        theatre_name = html.escape(str(row.get("theatre_name") or ""))
        city = html.escape(str(row.get("city") or ""))
        area = html.escape(str(row.get("area") or ""))

        show_date = html.escape(str(row.get("show_date") or ""))
        show_time = html.escape(str(row.get("show_time") or ""))
        screen_name = html.escape(str(row.get("screen_name") or ""))

        ticket_count = row.get("ticket_count") or 0
        ticket_price = float(row.get("ticket_price") or 0)
        convenience_fee = float(row.get("convenience_fee") or 0)
        total_amount = float(row.get("total_amount") or 0)

        payment_method = html.escape(str(row.get("payment_method") or ""))
        payment_status = html.escape(str(row.get("payment_status") or ""))
        booking_status = html.escape(str(row.get("booking_status") or ""))
        booked_at = html.escape(str(row.get("booked_at") or ""))

        if not movie_poster:
            movie_poster = "https://placehold.co/300x450/10253b/ffffff?text=MovieX"

        print(f"""
        <div class="booking-card">

            <div class="booking-header">

                <div>
                    Booking ID:
                    <span class="booking-code">{booking_code}</span>
                </div>

                <div class="status">
                    <i class="fa-solid fa-circle-check"></i>
                    {booking_status}
                </div>

            </div>

            <div class="booking-content">

                <img
                    src="{movie_poster}"
                    alt="{movie_title}"
                    class="poster"
                    onerror="this.onerror=null;this.src='https://placehold.co/300x450/10253b/ffffff?text=MovieX';">

                <div class="movie-details">

                    <h2 class="movie-title">
                        {movie_title}
                    </h2>

                    <div class="theatre">
                        <i class="fa-solid fa-building"></i>
                        {theatre_name}
                    </div>

                    <div class="location">
                        <i class="fa-solid fa-location-dot"></i>
                        {area}, {city}
                    </div>

                    <div class="details-grid">

                        <div class="detail-box">
                            <div class="detail-label">Show Date</div>
                            <div class="detail-value">{show_date}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Show Time</div>
                            <div class="detail-value">{show_time}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Screen</div>
                            <div class="detail-value">{screen_name}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Tickets</div>
                            <div class="detail-value">{ticket_count}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Ticket Price</div>
                            <div class="detail-value">₹{ticket_price:.2f}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Convenience Fee</div>
                            <div class="detail-value">₹{convenience_fee:.2f}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Payment Method</div>
                            <div class="detail-value">{payment_method}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Payment Status</div>
                            <div class="detail-value">{payment_status}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Booking Date</div>
                            <div class="detail-value">{booked_at}</div>
                        </div>

                        <div class="detail-box">
                            <div class="detail-label">Total Amount</div>
                            <div class="amount">₹{total_amount:.2f}</div>
                        </div>

                    </div>

                </div>

            </div>

        </div>
        """)

else:

    print("""
    <div class="empty-box">

        <i class="fa-solid fa-ticket"></i>

        <h2>No Bookings Yet!</h2>

        <p>
            You haven't booked any movies yet.
            Your tickets will appear here after booking.
        </p>

        <a href="movie_page.py" class="btn-blue">
            Explore Movies
        </a>

    </div>
    """)
    # ==========================================
    # FOOTER
    # ==========================================

    print("""
        <div style="text-align:center;margin:35px 0;">

            <a href="movie_page.py" class="btn-blue">
                <i class="fa-solid fa-film"></i>
                Book More Movies
            </a>

            <a href="home_page.py" class="btn-blue">
                <i class="fa-solid fa-house"></i>
                Home
            </a>

        </div>

    </div>

    </body>
    </html>
    """)

    # ==========================================
    # CLOSE DATABASE
    # ==========================================

    cur.close()
    con.close()
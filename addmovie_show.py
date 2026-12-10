#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")

import cgi
import cgitb
import pymysql
import html
from decimal import Decimal
from datetime import datetime


cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()
seller_id = form.getfirst("idd", "")
if not seller_id.isdigit() or int(seller_id) <= 0:
    print("""
    <script>
        alert("Seller ID missing");
        window.location.href="login.py";
    </script>
    """)
    raise SystemExit

message = ""
message_type = ""
page = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>MovieX | Add Movie Show</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            min-height: 100vh;
            font-family: 'Inter', sans-serif;
            color: #f5f7ff;
            background:
                radial-gradient(circle at 10% 0%, rgba(0, 112, 255, 0.14), transparent 35%),
                linear-gradient(135deg, #080d18, #101a2c 55%, #080d18);
        }

        .page-wrapper {
            max-width: 1100px;
            margin: auto;
            padding: 45px 20px;
        }

        .page-header {
            margin-bottom: 30px;
        }

        .page-header h2 {
            font-size: 28px;
            font-weight: 800;
            letter-spacing: -0.8px;
        }

        .page-header p {
            color: #8998b2;
            font-size: 14px;
            margin-top: 8px;
        }

        .show-card {
            background: rgba(19, 30, 49, 0.95);
            border: 1px solid rgba(115, 148, 195, 0.16);
            border-radius: 18px;
            padding: 35px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        }

        .section-heading {
            font-size: 17px;
            font-weight: 700;
            margin-bottom: 25px;
            color: #ffffff;
        }

        .form-label {
            color: #cbd7ea;
            font-size: 13px;
            font-weight: 600;
            margin-bottom: 9px;
        }

        .form-control,
        .form-select {
            min-height: 48px;
            background: #0b1423;
            border: 1px solid #293b56;
            border-radius: 9px;
            color: #ffffff;
            font-size: 14px;
            padding: 12px 14px;
        }

        .form-control::placeholder {
            color: #71819b;
        }

        .form-control:focus,
        .form-select:focus {
            background: #0b1423;
            color: #ffffff;
            border-color: #3485ff;
            box-shadow: 0 0 0 3px rgba(52, 133, 255, 0.12);
        }

        .form-select option {
            background: #121e32;
            color: white;
        }

        input[type="date"],
        input[type="time"] {
            color-scheme: dark;
        }

        .form-group {
            margin-bottom: 23px;
        }

        .form-hint {
            font-size: 11px;
            color: #71819b;
            margin-top: 7px;
        }

        .divider {
            border-color: #293950;
            opacity: 0.8;
            margin: 30px 0;
        }

        .btn-add-show {
            background: linear-gradient(135deg, #1675f9, #0753cb);
            color: white;
            border: none;
            border-radius: 9px;
            padding: 14px 25px;
            font-size: 14px;
            font-weight: 700;
            transition: 0.3s;
        }

        .btn-add-show:hover {
            background: linear-gradient(135deg, #398cff, #1769e0);
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(22, 117, 249, 0.25);
        }

        .btn-reset {
            background: #1b2a40;
            color: #cbd7ea;
            border: 1px solid #34445d;
            border-radius: 9px;
            padding: 14px 25px;
            font-size: 14px;
            font-weight: 600;
        }

        .btn-reset:hover {
            background: #263952;
            color: white;
        }

        @media (max-width: 768px) {

            .page-wrapper {
                padding: 25px 14px;
            }

            .show-card {
                padding: 22px 18px;
            }

            .page-header h2 {
                font-size: 23px;
            }

            .btn-add-show,
            .btn-reset {
                width: 100%;
            }

        }

    </style>
</head>

<body>

    <div class="page-wrapper">

        <div class="page-header">
            <h2>Add Movie Show</h2>
            <p>Schedule movies across your theatres and manage show timings.</p>
        </div>

        <div class="show-card">

            <h5 class="section-heading">Show Information</h5>

            <!-- MESSAGE -->

          <form method="POST" action="addmovie_show.py">
          <input type="hidden" name="idd" value="<!-- SELLER_ID -->">

                <div class="row">

                    <div class="col-md-6 form-group">

                        <label class="form-label">Select Movie</label>

                        <select name="movie_id" class="form-select" required>
                            <option value="">Choose Movie</option>
                            <!-- MOVIE_OPTIONS -->
                        </select>

                        <div class="form-hint">
                            Select an existing movie from your collection.
                        </div>

                    </div>

                    <div class="col-md-6 form-group">

                        <label class="form-label">Select Theatre</label>

                        <select name="theatre_id" class="form-select" required>
                            <option value="">Choose Theatre</option>
                            <!-- THEATRE_OPTIONS -->
                        </select>

                        <div class="form-hint">
                            Select an existing theatre.
                        </div>

                    </div>

                </div>

                <hr class="divider">

                <h5 class="section-heading">Screen & Schedule Details</h5>

                <div class="row">

                    <div class="col-md-6 form-group">

                        <label class="form-label">Screen Name</label>

                        <input type="text"
                               name="screen_name"
                               class="form-control"
                               placeholder="Example: Screen 1"
                               maxlength="100"
                               required>

                    </div>

                    <div class="col-md-6 form-group">

                        <label class="form-label">Show Date</label>

                        <input type="date"
                               name="show_date"
                               class="form-control"
                               required>

                    </div>

                    <div class="col-md-6 form-group">

                        <label class="form-label">Show Time</label>

                        <input type="time"
                               name="show_time"
                               class="form-control"
                               required>

                    </div>

                    <div class="col-md-6 form-group">

                        <label class="form-label">Ticket Price (INR)</label>

                        <input type="number"
                               name="ticket_price"
                               class="form-control"
                               placeholder="Enter ticket price"
                               min="0.01"
                               step="0.01"
                               required>

                    </div>

                </div>

                <hr class="divider">

                <h5 class="section-heading">Seat Information</h5>

                <div class="row">

                    <div class="col-md-6 form-group">

                        <label class="form-label">Total Seats</label>

                        <input type="number"
                               name="total_seats"
                               class="form-control"
                               placeholder="Enter total seats"
                               min="1"
                               required>

                    </div>

                </div>

                <hr class="divider">

                <div class="d-flex gap-3 flex-wrap">

                    <button type="submit"
                            name="submit"
                            value="Add Show"
                            class="btn btn-add-show">
                        Add Movie Show
                    </button>

                    <button type="reset"
                            class="btn btn-reset">
                        Reset Form
                    </button>

                </div>

            </form>

        </div>

    </div>

</body>
</html>
"""

# =====================================
# INSERT MOVIE SHOW
# =====================================

if form.getfirst("submit") == "Add Show":

    try:

        movie_id = form.getfirst("movie_id", "").strip()
        theatre_id = form.getfirst("theatre_id", "").strip()
        screen_name = form.getfirst("screen_name", "").strip()
        show_date = form.getfirst("show_date", "").strip()
        show_time = form.getfirst("show_time", "").strip()
        ticket_price = form.getfirst("ticket_price", "").strip()
        total_seats = form.getfirst("total_seats", "").strip()

        if not all([
            movie_id, theatre_id, screen_name,
            show_date, show_time, ticket_price, total_seats
        ]):
            raise ValueError("Please fill all fields.")

        movie_id = int(movie_id)
        theatre_id = int(theatre_id)
        total_seats = int(total_seats)
        price = Decimal(ticket_price)

        if movie_id <= 0 or theatre_id <= 0:
            raise ValueError("Select a valid movie and theatre.")

        if not screen_name or len(screen_name) > 100:
            raise ValueError("Enter a valid screen name.")

        if not price.is_finite() or price <= 0:
            raise ValueError("Enter a valid ticket price.")

        if total_seats <= 0:
            raise ValueError("Enter valid seat count.")

        datetime.strptime(show_date, "%Y-%m-%d")
        datetime.strptime(show_time, "%H:%M")

        # CHECK MOVIE

        # CHECK MOVIE OWNERSHIP

        cur.execute("""
            SELECT id
            FROM movie_reg
            WHERE id=%s AND seller_id=%s
        """, (movie_id, seller_id))

        if not cur.fetchone():
            raise ValueError("Movie not found or does not belong to your account.")

        # CHECK THEATRE OWNERSHIP

        cur.execute("""
            SELECT theatre_id
            FROM add_theatres
            WHERE theatre_id=%s AND seller_id=%s
        """, (theatre_id, seller_id))

        if not cur.fetchone():
            raise ValueError("Theatre not found or does not belong to your account.")

        # INSERT DATA

        cur.execute("""
            INSERT INTO movieshow
            (
                movie_id,
                theatre_id,
                screen_name,
                show_date,
                show_time,
                ticket_price,
                total_seats,
                available_seats
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            movie_id,
            theatre_id,
            screen_name,
            show_date,
            show_time,
            price,
            total_seats,
            total_seats
        ))


        con.commit()

        print(f"""
        <script>
        alert("Show Added Successfully");
        window.location.href = "addshow_detail.py?idd={seller_id}";
        </script>
        """)
        raise SystemExit

    except Exception as e:

        con.rollback()
        message = str(e)
        message_type = "danger"


# =====================================
# FETCH MOVIES
# =====================================

# FETCH MOVIES
cur.execute("""
    SELECT id, movie_title
    FROM movie_reg
    WHERE seller_id=%s
    ORDER BY movie_title
""", (seller_id,))
movies = cur.fetchall()


# =====================================
# FETCH THEATRES
# =====================================

# FETCH THEATRES
cur.execute("""
    SELECT theatre_id, theatre_name
    FROM add_theatres
    WHERE seller_id=%s
    ORDER BY theatre_name
""", (seller_id,))
theatres = cur.fetchall()


# =====================================
# GENERATE MOVIE OPTIONS
# =====================================

movie_options = ""

for movie in movies:

    movie_options += (
        f'<option value="{movie[0]}">'
        f'{html.escape(str(movie[1]))}'
        f'</option>'
    )


# =====================================
# GENERATE THEATRE OPTIONS
# =====================================

theatre_options = ""

for theatre in theatres:

    theatre_options += (
        f'<option value="{theatre[0]}">'
        f'{html.escape(str(theatre[1]))}'
        f'</option>'
    )


# =====================================
# GENERATE STATUS MESSAGE
# =====================================

status_message = ""

if message:

    status_message = (
        f'<div class="alert alert-{message_type}">'
        f'{html.escape(message)}'
        f'</div>'
    )


# =====================================
# REPLACE HTML PLACEHOLDERS
# =====================================

page = page.replace(
    "<!-- MOVIE_OPTIONS -->",
    movie_options
)

page = page.replace(
    "<!-- THEATRE_OPTIONS -->",
    theatre_options
)

page = page.replace(
    "<!-- MESSAGE -->",
    status_message
)


# =====================================
# DISPLAY PAGE
# =====================================
page = page.replace("<!-- SELLER_ID -->", html.escape(seller_id))
print(page)

cur.close()
con.close()

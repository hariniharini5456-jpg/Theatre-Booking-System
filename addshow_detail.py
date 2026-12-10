#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql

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
print("""
<!Doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>add product details</title>

    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">


<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

  </head>
  <style>

    body {
        background: linear-gradient(135deg, #071426, #0b1f3a, #102d52);
        font-family: Arial, sans-serif;
        min-height: 100vh;
        color: #eaf2ff;
    }

    .table-container {
        width: 95%;
        margin: 35px auto;
        background: #0d1d33;
        padding: 28px;
        border-radius: 16px;
        border: 1px solid rgba(96, 165, 250, 0.2);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        overflow-x: auto;
    }

    .table-container h2 {
        margin-bottom: 25px;
        color: #60a5fa;
        font-size: 27px;
        font-weight: 700;
        letter-spacing: 0.5px;
    }

    table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        overflow: hidden;
        border-radius: 10px;
        background: #10233d;
    }

    table th {
        background: linear-gradient(135deg, #174a83, #123765);
        color: #ffffff;
        padding: 16px 14px;
        text-align: center;
        font-size: 14px;
        font-weight: 700;
        white-space: nowrap;
        border-bottom: 2px solid #2563a6;
    }

    table td {
        padding: 14px;
        text-align: center;
        color: #d8e5f5;
        font-size: 14px;
        border-bottom: 1px solid #243a55;
        vertical-align: middle;
    }

    table tbody tr {
        transition: background 0.25s ease;
    }

    table tbody tr:nth-child(even) {
        background: #0b1b30;
    }

    table tbody tr:hover {
        background: #193553;
    }

    table tbody tr:last-child td {
        border-bottom: none;
    }

    .product-img {
        width: 75px;
        height: 75px;
        border-radius: 10px;
        object-fit: cover;
        border: 2px solid #31577e;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
        transition: transform 0.25s ease, border-color 0.25s ease;
    }

    .product-img:hover {
        transform: scale(1.08);
        border-color: #60a5fa;
    }

    .edit-btn {
        display: inline-block;
        background: linear-gradient(135deg, #2563eb, #1d4ed8);
        color: #ffffff;
        padding: 9px 18px;
        border-radius: 8px;
        text-decoration: none;
        font-size: 13px;
        font-weight: 700;
        white-space: nowrap;
        border: 1px solid rgba(147, 197, 253, 0.2);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
        transition: all 0.25s ease;
    }

    .edit-btn:hover {
        background: linear-gradient(135deg, #3b82f6, #2563eb);
        color: #ffffff;
        transform: translateY(-2px);
        box-shadow: 0 7px 18px rgba(37, 99, 235, 0.35);
    }

    .edit-btn:active {
        transform: translateY(0);
    }

    /* Responsive layout */
    @media (max-width: 768px) {
        .table-container {
            width: 100%;
            margin: 15px auto;
            padding: 16px;
            border-radius: 12px;
        }

        .table-container h2 {
            font-size: 22px;
        }

        table th,
        table td {
            padding: 11px 12px;
            font-size: 12px;
        }

        .product-img {
            width: 58px;
            height: 58px;
        }

        .edit-btn {
            padding: 8px 12px;
            font-size: 12px;
        }
    }

    @media (max-width: 480px) {
        .table-container {
            padding: 12px;
        }

        .table-container h2 {
            font-size: 20px;
        }
    }
/* Fix Edit Movie Modal text visibility */
.modal-content {
    background-color: #ffffff !important;
    color: #212529 !important;
}

.modal-content .modal-header {
    background: #0d6efd !important;
    color: #ffffff !important;
}

.modal-content .modal-title {
    color: #ffffff !important;
}

.modal-content .modal-body,
.modal-content .form-label {
    color: #212529 !important;
}

.modal-content .form-control,
.modal-content .form-select {
    color: #212529 !important;
    background-color: #ffffff !important;
    border: 1px solid #ced4da;
}

.modal-content .form-control:focus,
.modal-content .form-select:focus {
    color: #212529 !important;
    background-color: #ffffff !important;
    border-color: #86b7fe;
    box-shadow: 0 0 0 0.2rem rgba(13, 110, 253, 0.15);
}

.modal-content .text-muted {
    color: #6c757d !important;
}

.modal-content .btn-close-white {
    filter: none;
}
  </style>
 <body>
    <div class="table-container">
        <table>

            <tr>
                <th>S.No</th>
                <th>Show ID</th>
                <th>Movie ID</th>
                <th>Theatre ID</th>
                <th>Screen Name</th>
                <th>Show Date</th>
                <th>Show Time</th>
                <th>Ticket Price</th>
                <th>Total Seats</th>
                <th>Available Seats</th>
                <th>Action</th>
            </tr>
""")
query = """
    SELECT movieshow.*
    FROM movieshow
    JOIN movie_reg
        ON movieshow.movie_id = movie_reg.id
    JOIN add_theatres
        ON movieshow.theatre_id = add_theatres.theatre_id
    WHERE movie_reg.seller_id=%s
      AND add_theatres.seller_id=%s
    ORDER BY movieshow.show_id DESC
"""

cur.execute(query, (seller_id, seller_id))
data = cur.fetchall()

print(f"<p style='color:white;'>Total shows found: {len(data)}</p>")

sn = 0

for i in data:
    sn += 1

    # =====================================
    # TABLE ROW
    # =====================================
    print(f"""
    <tr>
        <td>{sn}</td>
        <td>{i[0]}</td>
        <td>{i[1]}</td>
        <td>{i[2]}</td>
        <td>{i[3]}</td>
        <td>{i[4]}</td>
        <td>{i[5]}</td>
        <td>Rs. {i[6]}</td>
        <td>{i[7]}</td>
        <td>{i[8]}</td>

        <td>
            <button type="button"
                class="btn btn-primary"
                data-bs-toggle="modal"
                data-bs-target="#myModal{i[0]}">
                Edit
            </button>
        </td>
    </tr>
    """)

    # =====================================
    # EDIT MOVIE SHOW MODAL
    # =====================================
    print(f"""
    <div class="modal fade" id="myModal{i[0]}" tabindex="-1">
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content">

             <form method="post">
    <input type="hidden" name="idd" value="{seller_id}">

                    <div class="modal-header bg-primary text-white">
                        <h5 class="modal-title">Edit Movie Show</h5>

                        <button type="button"
                            class="btn-close btn-close-white"
                            data-bs-dismiss="modal">
                        </button>
                    </div>

                    <div class="modal-body">

                        <input type="hidden" name="show_id"
                            value="{i[0]}">

                        <div class="row">

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Movie ID</label>
                                <input type="number" name="movie_id"
                                    class="form-control"
                                    value="{i[1]}" min="1" required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Theatre ID</label>
                                <input type="number" name="theatre_id"
                                    class="form-control"
                                    value="{i[2]}" min="1" required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Screen Name</label>
                                <input type="text" name="screen_name"
                                    class="form-control"
                                    value="{i[3] or ''}" required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Show Date</label>
                                <input type="date" name="show_date"
                                    class="form-control"
                                    value="{i[4].strftime('%Y-%m-%d') if i[4] else ''}"
                                    required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Show Time</label>
                                <input type="time" name="show_time"
                                    class="form-control"
                                    value="{i[5].strftime('%H:%M') if hasattr(i[5], 'strftime') else str(i[5] or '')[:5]}"
                                    required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Ticket Price</label>
                                <input type="number" name="ticket_price"
                                    class="form-control"
                                    value="{i[6]}" min="0" step="0.01" required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Total Seats</label>
                                <input type="number" name="total_seats"
                                    class="form-control"
                                    value="{i[7]}" min="1" required>
                            </div>

                            <div class="col-md-6 mb-3">
                                <label class="form-label">Available Seats</label>
                                <input type="number" name="available_seats"
                                    class="form-control"
                                    value="{i[8]}" min="0" required>
                            </div>

                        </div>
                    </div>

                  
<div class="modal-footer">

    <button type="submit"
        name="delete_show"
        value="Delete Show"
        class="btn btn-danger"
        formnovalidate
        onclick="return confirm('Are you sure you want to delete this movie show?');">

        <i class="fa fa-trash"></i> Delete Show
    </button>

    <button type="button"
        class="btn btn-secondary"
        data-bs-dismiss="modal">
        Close
    </button>

    <button type="submit"
        name="update"
        value="Update Show"
        class="btn btn-success">
        Update Show
    </button>

</div>

                    

                </form>

            </div>
        </div>
    </div>
    """)


# =====================================
# DELETE AND UPDATE MOVIE SHOW
# =====================================

delete_show = form.getvalue("delete_show")
update = form.getvalue("update")


# =====================================
# DELETE MOVIE SHOW
# =====================================

if delete_show == "Delete Show":

    show_id = form.getfirst("show_id", "")

    if not show_id.isdigit():

        print("""
        <script>
            alert("Invalid Show ID!");
            history.back();
        </script>
        """)

    else:

        # Check whether show exists
        cur.execute("""
            SELECT movieshow.show_id
            FROM movieshow
            JOIN movie_reg
                ON movieshow.movie_id = movie_reg.id
            JOIN add_theatres
                ON movieshow.theatre_id = add_theatres.theatre_id
            WHERE movieshow.show_id=%s
              AND movie_reg.seller_id=%s
              AND add_theatres.seller_id=%s
        """, (show_id, seller_id, seller_id))

        show = cur.fetchone()

        if show is None:

            print("""
            <script>
                alert("Movie Show not found!");
                history.back();
            </script>
            """)

        else:

            cur.execute("""
                DELETE FROM movieshow
                WHERE show_id=%s
            """, (show_id,))
            con.commit()

            print("""
            <script>
                alert("Movie Show Deleted Successfully!");
                window.location.href =
                    window.location.pathname + window.location.search;
            </script>
            """)

# =====================================
# UPDATE MOVIE SHOW
# =====================================

elif update == "Update Show":

    show_id = form.getfirst("show_id", "")
    movie_id = form.getfirst("movie_id", "")
    theatre_id = form.getfirst("theatre_id", "")
    screen_name = form.getfirst("screen_name", "").strip()
    show_date = form.getfirst("show_date", "")
    show_time = form.getfirst("show_time", "")
    ticket_price = form.getfirst("ticket_price", "")
    total_seats = form.getfirst("total_seats", "")
    available_seats = form.getfirst("available_seats", "")

    # Validate IDs
    if not all(x.isdigit() for x in [show_id, movie_id, theatre_id]):
        raise ValueError("Invalid show, movie or theatre ID.")

    # CHECK SHOW OWNERSHIP
    cur.execute("""
        SELECT movieshow.show_id
        FROM movieshow
        JOIN movie_reg
            ON movieshow.movie_id = movie_reg.id
        JOIN add_theatres
            ON movieshow.theatre_id = add_theatres.theatre_id
        WHERE movieshow.show_id=%s
          AND movie_reg.seller_id=%s
          AND add_theatres.seller_id=%s
    """, (show_id, seller_id, seller_id))

    if not cur.fetchone():
        raise ValueError("Show not found or does not belong to your account.")

    # CHECK MOVIE OWNERSHIP
    cur.execute("""
        SELECT id
        FROM movie_reg
        WHERE id=%s AND seller_id=%s
    """, (movie_id, seller_id))

    if not cur.fetchone():
        raise ValueError("Movie does not belong to your account.")

    # CHECK THEATRE OWNERSHIP
    cur.execute("""
        SELECT theatre_id
        FROM add_theatres
        WHERE theatre_id=%s AND seller_id=%s
    """, (theatre_id, seller_id))

    if not cur.fetchone():
        raise ValueError("Theatre does not belong to your account.")

    # UPDATE SHOW
    query = """
        UPDATE movieshow
        SET movie_id=%s,
            theatre_id=%s,
            screen_name=%s,
            show_date=%s,
            show_time=%s,
            ticket_price=%s,
            total_seats=%s,
            available_seats=%s
        WHERE show_id=%s
    """

    values = (
        movie_id,
        theatre_id,
        screen_name,
        show_date,
        show_time,
        ticket_price,
        total_seats,
        available_seats,
        show_id
    )

    cur.execute(query, values)
    con.commit()

    print(f"""
        <script>
            alert("Movie Show Updated Successfully");
            window.location.href =
                "addshow_detail.py?idd={seller_id}";
        </script>
    """)
    raise SystemExit
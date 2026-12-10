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
                <th>Theatre ID</th>
                <th>Seller ID</th>
                <th>Theatre Name</th>
                <th>Theatre Image</th>
                <th>Theatre Type</th>
                <th>City</th>
                <th>Area</th>
                <th>Full Address</th>
                <th>Contact Number</th>
                <th>Email</th>
                <th>Status</th>
                <th>Created At</th>
                <th>Action</th>
            </tr>
""")
query = """
SELECT * FROM add_theatres
WHERE seller_id=%s
ORDER BY theatre_id DESC
"""

cur.execute(query, (seller_id,))
data = cur.fetchall()

print(f"<p style='color:white;'>Total theatres found: {len(data)}</p>")

sn = 0

for i in data:
    sn += 1

    created = i[11].strftime("%d-%m-%Y %H:%M:%S") if i[11] else ""
    img = "uploads/" + str(i[3] or "")

    print(f"""
    <tr>
        <td>{sn}</td>
        <td>{i[0]}</td>
        <td>{i[1]}</td>
        <td>{i[2]}</td>
        <td><img src="{img}" width="60" height="60"></td>
        <td>{i[4]}</td>
        <td>{i[5]}</td>
        <td>{i[6]}</td>
        <td>{i[7]}</td>
        <td>{i[8]}</td>
        <td>{i[9]}</td>
        <td>{i[10]}</td>
        <td>{created}</td>
        <td>
            <button type="button" class="btn btn-primary"
                data-bs-toggle="modal"
                data-bs-target="#myModal{i[0]}">
                Edit
            </button>
        </td>
    </tr>
    """)
    print(f"""
    <div class="modal fade" id="myModal{i[0]}" tabindex="-1">
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content">

                <form method="post" enctype="multipart/form-data">
                <input type="hidden" name="idd" value="{seller_id}">
                    <div class="modal-header bg-primary text-white">
                        <h5 class="modal-title">Edit Theatre</h5>
                        <button type="button"
                            class="btn-close btn-close-white"
                            data-bs-dismiss="modal"></button>
                    </div>

                    <div class="modal-body">

                        <input type="hidden" name="theatre_id"
                            value="{i[0]}">

                        <label class="form-label">Theatre Name</label>
                        <input type="text" name="theatre_name"
                            class="form-control" value="{i[2] or ''}" required>

                        <br>

                        <label class="form-label">Theatre Type</label>
                        <select name="theatre_type" class="form-select" required>
                            <option value="Multiplex"
                            {"selected" if i[4] == "Multiplex" else ""}>
                                Multiplex
                            </option>

                            <option value="Single Screen"
                            {"selected" if i[4] == "Single Screen" else ""}>
                                Single Screen
                            </option>
                        </select>

                        <br>

                        <label class="form-label">City</label>
                        <input type="text" name="city"
                            class="form-control" value="{i[5] or ''}" required>

                        <br>

                        <label class="form-label">Area</label>
                        <input type="text" name="area"
                            class="form-control" value="{i[6] or ''}">

                        <br>

                        <label class="form-label">Full Address</label>
                        <textarea name="full_address"
                            class="form-control" rows="3" required>{i[7] or ''}</textarea>

                        <br>

                        <label class="form-label">Contact Number</label>
                        <input type="text" name="contact_number"
                            class="form-control" value="{i[8] or ''}" required>

                        <br>

                        <label class="form-label">Email</label>
                        <input type="email" name="email"
                            class="form-control" value="{i[9] or ''}" required>

                        <br>

                        <label class="form-label">Change Theatre Image</label>
                        <input type="file" name="theatre_image"
                            class="form-control" accept="image/*">

                        <br>

                        <img src="uploads/{i[3] or ''}"
                            width="120" height="90"
                            style="object-fit:cover;">

                        <small class="text-muted d-block mt-2">
                            Leave empty to keep the existing image.
                        </small>

                    </div>

                  
<div class="modal-footer">

    <!-- DELETE THEATRE -->
    <button type="submit"
        name="delete_theatre"
        value="Delete Theatre"
        class="btn btn-danger"
        formnovalidate
        onclick="return confirm('Are you sure you want to delete this theatre permanently?');">

        <i class="fa fa-trash"></i> Delete Theatre
    </button>

    <button type="button"
        class="btn btn-secondary"
        data-bs-dismiss="modal">
        Close
    </button>

    <button type="submit"
        name="update"
        value="Update Theatre"
        class="btn btn-success">
        Update Theatre
    </button>

</div>
                </form>

            </div>
        </div>
    </div>
    """)



    # =====================================
    # DELETE THEATRE
    # =====================================

    delete_theatre = form.getvalue("delete_theatre")
    update = form.getvalue("update")

    import os
    import uuid

    upload_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "uploads"
    )

    if delete_theatre == "Delete Theatre":

        theatre_id = form.getfirst("theatre_id", "")

        if not theatre_id.isdigit():

            print("""
            <script>
                alert("Invalid Theatre ID");
                history.back();
            </script>
            """)

        else:

            # FIRST: Get theatre details from add_theatres
            cur.execute("""
                SELECT theatre_id, theatre_image, theatre_name
                FROM add_theatres
                WHERE theatre_id=%s AND seller_id=%s
            """, (theatre_id, seller_id))
            theatre = cur.fetchone()

            if theatre is None:

                print("""
                <script>
                    alert("Theatre not found!");
                    history.back();
                </script>
                """)

            else:

                # SECOND: Find linked movie shows
                cur.execute("""
                    SELECT show_id, movie_id, screen_name,
                           show_date, show_time
                    FROM movieshow
                    WHERE theatre_id=%s
                """, (theatre_id,))

                linked_shows = cur.fetchall()

                if len(linked_shows) > 0:

                    print("""
                    <div style="background:#fff3cd; padding:20px;
                                margin:30px; border-radius:10px; color:#333;">

                        <h3>Cannot Delete Theatre!</h3>
                        <p>Movie shows are linked to this theatre.</p>

                        <table border="1" cellpadding="10">
                            <tr>
                                <th>Show ID</th>
                                <th>Movie ID</th>
                                <th>Screen</th>
                                <th>Date</th>
                                <th>Time</th>
                            </tr>
                    """)

                    for show in linked_shows:
                        print(f"""
                        <tr>
                            <td>{show[0]}</td>
                            <td>{show[1]}</td>
                            <td>{show[2]}</td>
                            <td>{show[3]}</td>
                            <td>{show[4]}</td>
                        </tr>
                        """)

                    print("""
                        </table>
                        <br>
                        <a href="javascript:history.back()"
                           class="btn btn-primary">Go Back</a>
                    </div>
                    """)

                else:

                    # THIRD: Delete theatre from database
                    cur.execute("""
                        DELETE FROM add_theatres
                        WHERE theatre_id=%s AND seller_id=%s
                    """, (theatre_id, seller_id))

                    con.commit()

                    # FOURTH: Delete theatre image
                    image_name = os.path.basename(theatre[1] or "")

                    if image_name:

                        image_path = os.path.join(
                            upload_dir,
                            image_name
                        )

                        if os.path.isfile(image_path):
                            os.remove(image_path)

                    print("""
                    <script>
                        alert("Theatre Deleted Successfully!");
                        window.location.href =
                            window.location.pathname + window.location.search;
                    </script>
                    """)


    # =====================================
    # UPDATE THEATRE
    # =====================================
    elif update == "Update Theatre":

        theatre_id = form.getvalue("theatre_id")
        theatre_name = form.getvalue("theatre_name")
        theatre_type = form.getvalue("theatre_type")
        city = form.getvalue("city")
        area = form.getvalue("area")
        full_address = form.getvalue("full_address")
        contact_number = form.getvalue("contact_number")
        email = form.getvalue("email")

        os.makedirs(upload_dir, exist_ok=True)

        # Get existing theatre image
        cur.execute("""
            SELECT theatre_image
            FROM add_theatres
            WHERE theatre_id=%s AND seller_id=%s
        """, (theatre_id, seller_id))

        existing_theatre = cur.fetchone()

        if existing_theatre is None:

            print("""
            <script>
                alert("Theatre not found");
                history.back();
            </script>
            """)

        else:

            # Keep old image
            theatre_image = existing_theatre[0] or ""

            if "theatre_image" in form:

                image = form["theatre_image"]

                if image.filename:
                    ext = os.path.splitext(
                        os.path.basename(image.filename)
                    )[1].lower()

                    theatre_image = uuid.uuid4().hex + ext

                    image_path = os.path.join(
                        upload_dir,
                        theatre_image
                    )

                    with open(image_path, "wb") as f:
                        f.write(image.file.read())

            # Update theatre details
            query = """
            UPDATE add_theatres
            SET theatre_name=%s,
                theatre_image=%s,
                theatre_type=%s,
                city=%s,
                area=%s,
                full_address=%s,
                contact_number=%s,
                email=%s
            WHERE theatre_id=%s AND seller_id=%s
            """

            values = (
                theatre_name,
                theatre_image,
                theatre_type,
                city,
                area,
                full_address,
                contact_number,
                email,
                theatre_id,
                seller_id
            )

            cur.execute(query, values)
            con.commit()

            print("""
            <script>
                alert("Theatre Updated Successfully");
                window.location.href =
                    window.location.pathname + window.location.search;
            </script>
            """)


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
    alert('Seller ID missing');
    window.location.href='login.py';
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
<th>Movie ID</th>
<th>Movie Title</th>
<th>Movie Poster</th>
<th>Genre</th>
<th>Language</th>
<th>Duration (Minutes)</th>
<th>Release Date</th>
<th>Certificate</th>
<th>Director</th>
<th>Cast</th>
<th>Cast Images</th>
<th>Movie Description</th>
<th>Created Time</th>
<th>Action</th>
</tr>
""")

query = """
SELECT * FROM movie_reg
WHERE seller_id = %s
ORDER BY id DESC
"""
cur.execute(query, (seller_id,))
data = cur.fetchall()
sn = 0
for i in data:
    sn += 1

    created = i[13].strftime('%Y-%m-%d %H:%M:%S') if i[13] else ""
    img = "uploads/" + str(i[2])
    # MOVIE TABLE ROW
    print(f"""
    <tr>
        <td>{sn}</td>
        <td>{i[0]}</td>
        <td>{i[1]}</td>
        <td>
            <img src="{img}" width="60px" height="60px">
        </td>
        <td>{i[3]}</td>
        <td>{i[4]}</td>
        <td>{i[5]} minutes</td>
        <td>{i[6]}</td>
        <td>{i[7]}</td>
        <td>{i[8]}</td>
        <td>{i[9]}</td>
        <td>{i[10]}</td>
        <td>{i[11]}</td>
        <td>{created}</td>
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

    # EDIT MOVIE MODAL
    print(f"""
    <div class="modal fade" id="myModal{i[0]}" tabindex="-1">
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content">

                <form method="post" enctype="multipart/form-data">

                    <div class="modal-header bg-primary text-white">
                        <h5 class="modal-title">Edit Movie</h5>
                        <button type="button"
                            class="btn-close btn-close-white"
                            data-bs-dismiss="modal"></button>
                    </div>

                    <div class="modal-body">

                        <input type="hidden" name="id" value="{i[0]}">
                        <input type="hidden" name="idd" value="{seller_id}">

                        <div class="row">
                            <div class="col-md-6">
                                <label class="form-label">Movie Title</label>
                                <input type="text" name="movie_title"
                                    class="form-control"
                                    value="{i[1] or ''}" required>
                            </div>

                            <div class="col-md-6">
                                <label class="form-label">Genre</label>
                                <select name="genre" class="form-select" required>
                                    <option value="Action" {"selected" if i[3] == "Action" else ""}>Action</option>
                                    <option value="Comedy" {"selected" if i[3] == "Comedy" else ""}>Comedy</option>
                                    <option value="Drama" {"selected" if i[3] == "Drama" else ""}>Drama</option>
                                    <option value="Thriller" {"selected" if i[3] == "Thriller" else ""}>Thriller</option>
                                    <option value="Romance" {"selected" if i[3] == "Romance" else ""}>Romance</option>
                                    <option value="Horror" {"selected" if i[3] == "Horror" else ""}>Horror</option>
                                    <option value="Sci-Fi" {"selected" if i[3] == "Sci-Fi" else ""}>Sci-Fi</option>
                                    <option value="Adventure" {"selected" if i[3] == "Adventure" else ""}>Adventure</option>
                                    <option value="Crime" {"selected" if i[3] == "Crime" else ""}>Crime</option>
                                    <option value="Fantasy" {"selected" if i[3] == "Fantasy" else ""}>Fantasy</option>
                                </select>
                            </div>
                        </div>

                        <br>

                        <div class="row">
                            <div class="col-md-6">
                                <label class="form-label">Language</label>
                                <select name="language" class="form-select" required>
                                    <option value="Tamil" {"selected" if i[4] == "Tamil" else ""}>Tamil</option>
                                    <option value="English" {"selected" if i[4] == "English" else ""}>English</option>
                                    <option value="Telugu" {"selected" if i[4] == "Telugu" else ""}>Telugu</option>
                                    <option value="Hindi" {"selected" if i[4] == "Hindi" else ""}>Hindi</option>
                                    <option value="Malayalam" {"selected" if i[4] == "Malayalam" else ""}>Malayalam</option>
                                    <option value="Kannada" {"selected" if i[4] == "Kannada" else ""}>Kannada</option>
                                    <option value="Other" {"selected" if i[4] == "Other" else ""}>Other</option>
                                </select>
                            </div>

                            <div class="col-md-6">
                                <label class="form-label">Duration (Minutes)</label>
                                <input type="number" name="duration"
                                    class="form-control"
                                    value="{i[5] or ''}" min="1" required>
                            </div>
                        </div>

                        <br>

                        <div class="row">
                            <div class="col-md-6">
                                <label class="form-label">Release Date</label>
                                <input type="date" name="release_date"
                                    class="form-control"
                                    value="{i[6].strftime('%Y-%m-%d') if i[6] else ''}"
                                    required>
                            </div>

                            <div class="col-md-6">
                                <label class="form-label">Certificate</label>
                                <select name="certificate" class="form-select" required>
                                    <option value="U" {"selected" if i[7] == "U" else ""}>U</option>
                                    <option value="UA" {"selected" if i[7] == "UA" else ""}>UA</option>
                                    <option value="A" {"selected" if i[7] == "A" else ""}>A</option>
                                    <option value="S" {"selected" if i[7] == "S" else ""}>S</option>
                                </select>
                            </div>
                        </div>

                        <br>

                        <div class="row">
                            <div class="col-md-6">
                                <label class="form-label">Director</label>
                                <input type="text" name="director"
                                    class="form-control"
                                    value="{i[8] or ''}" required>
                            </div>

                            <div class="col-md-6">
                                <label class="form-label">Cast</label>
                                <textarea name="cast" class="form-control"
                                    rows="3" required>{i[9] or ''}</textarea>
                            </div>
                        </div>

                        <br>

                        <label class="form-label">Movie Description</label>
                        <textarea name="movie_description"
                            class="form-control" rows="4"
                            required>{i[11] or ''}</textarea>

                        <br>

                        <label class="form-label">Change Movie Poster</label>
                        <input type="file" name="movie_poster"
                            class="form-control" accept="image/*">

                        <br>

                        <img src="uploads/{i[2] or ''}"
                            width="120" alt="Current movie poster">

                        <br><br>

                        <label class="form-label">Change Cast Images</label>
                        <input type="file" name="cast_images"
                            class="form-control" accept="image/*" multiple>

                        <small class="text-muted">
                            Leave image fields empty to keep the existing images.
                        </small>

                    </div>

                   
<div class="modal-footer">

    <!-- DELETE MOVIE BUTTON -->
<button type="submit"
    name="delete_movie"
    value="Delete Movie"
    class="btn btn-danger"
    formnovalidate
    onclick="return confirm('Are you sure you want to delete this movie permanently?');">

    <i class="fa-solid fa-trash"></i> Delete Movie
</button>

    <!-- CLOSE BUTTON -->
    <button type="button"
        class="btn btn-secondary"
        data-bs-dismiss="modal">

        Close
    </button>

    <!-- UPDATE SHOW BUTTON -->
    <button type="submit"
        name="update"
        value="Update Show"
        class="btn btn-success">

        <i class="fa-solid fa-pen-to-square"></i> Update Show
    </button>

</div>

                </form>
            </div>
        </div>
    </div>
    """)

    
    # =====================================
    # DELETE MOVIE
    # =====================================

    delete_movie = form.getvalue("delete_movie")
    update = form.getvalue("update")

    import os
    import uuid

    upload_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "uploads"
    )

    if delete_movie == "Delete Movie":

        movie_id = form.getfirst("id", "").strip()

        if not movie_id.isdigit():

            print("""
            <script>
                alert("Invalid Movie ID!");
                history.back();
            </script>
            """)

        else:

            # FIRST: Get movie details
            cur.execute("""
                SELECT id, movie_title, movie_poster, cast_images
                FROM movie_reg
                WHERE id=%s AND seller_id=%s
            """, (movie_id, seller_id))

            movie = cur.fetchone()

            if movie is None:

                print("""
                <script>
                    alert("Movie not found!");
                    history.back();
                </script>
                """)

            else:

                # SECOND: Check linked shows
                cur.execute("""
                    SELECT show_id, theatre_id, screen_name,
                           show_date, show_time
                    FROM movieshow
                    WHERE movie_id=%s
                """, (movie_id,))

                linked_shows = cur.fetchall()

                if linked_shows:

                    print("""
                    <h3>Cannot Delete Movie!</h3>
                    <p>This movie has existing theatre shows.</p>

                    <table border="1" cellpadding="10">
                        <tr>
                            <th>Show ID</th>
                            <th>Theatre ID</th>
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
                    <a href="javascript:history.back()">Go Back</a>
                    """)

                else:

                    # THIRD: Store image filenames
                    poster_filename = movie[2] or ""

                    cast_filenames = [
                        name.strip()
                        for name in (movie[3] or "").split(",")
                        if name.strip()
                    ]

                    # FOURTH: Delete movie record
                    cur.execute("""
                        DELETE FROM movie_reg
                        WHERE id=%s
                    """, (movie_id,))

                    if cur.rowcount == 1:

                        con.commit()

                        # FIFTH: Delete associated images
                        image_files = [poster_filename] + cast_filenames

                        for image_name in image_files:

                            image_name = os.path.basename(image_name)

                            if image_name:
                                image_path = os.path.join(
                                    upload_dir,
                                    image_name
                                )

                                if os.path.isfile(image_path):
                                    os.remove(image_path)

                        print(f"""
                        <script>
                            alert("Movie Deleted Successfully!");
                            window.location.href =
                                "addmovie_detail.py?idd={seller_id}";
                        </script>
                        """)

                    else:

                        con.rollback()

                        print("""
                        <script>
                            alert("Movie was not deleted. Please try again.");
                            history.back();
                        </script>
                        """)



    # =====================================
    # UPDATE MOVIE
    # =====================================

    elif update:

        movie_id = form.getvalue("id")
        movie_title = form.getvalue("movie_title")
        genre = form.getvalue("genre")
        language = form.getvalue("language")
        duration = form.getvalue("duration")
        release_date = form.getvalue("release_date")
        certificate = form.getvalue("certificate")
        director = form.getvalue("director")
        movie_cast = form.getvalue("cast")
        movie_description = form.getvalue("movie_description")

        poster = form["movie_poster"]
        cast_images = form["cast_images"]

        os.makedirs(upload_dir, exist_ok=True)

        # Get existing movie details
        cur.execute("""
            SELECT movie_poster, cast_images
            FROM movie_reg
            WHERE id=%s AND seller_id=%s
        """, (movie_id, seller_id))

        existing_movie = cur.fetchone()

        if existing_movie is None:

            print("""
                 <script>
                     alert("Movie not found");
                     history.back();
                 </script>
                 """)

        else:

            poster_filename = existing_movie[0]
            cast_images_text = existing_movie[1] or ""

            # Update poster only if new one selected
            if poster.filename:
                ext = os.path.splitext(
                    os.path.basename(poster.filename)
                )[1].lower()

                poster_filename = uuid.uuid4().hex + ext

                with open(
                        os.path.join(upload_dir, poster_filename), "wb"
                ) as f:
                    f.write(poster.file.read())

            # Update cast images only if new images selected
            new_cast_images = (
                cast_images if isinstance(cast_images, list)
                else [cast_images]
            )

            new_cast_filenames = []

            for photo in new_cast_images:

                if photo.filename:
                    ext = os.path.splitext(
                        os.path.basename(photo.filename)
                    )[1].lower()

                    cast_filename = uuid.uuid4().hex + ext

                    with open(
                            os.path.join(upload_dir, cast_filename), "wb"
                    ) as f:
                        f.write(photo.file.read())

                    new_cast_filenames.append(cast_filename)

            if new_cast_filenames:
                cast_images_text = ",".join(new_cast_filenames)

            query = """
                     UPDATE movie_reg
                     SET movie_title=%s,
                         movie_poster=%s,
                         genre=%s,
                         language=%s,
                         duration=%s,
                         release_date=%s,
                         certificate=%s,
                         director=%s,
                         `cast`=%s,
                         cast_images=%s,
                         movie_description=%s
                     WHERE id=%s AND seller_id=%s
                 """

            values = (
                movie_title,
                poster_filename,
                genre,
                language,
                duration,
                release_date,
                certificate,
                director,
                movie_cast,
                cast_images_text,
                movie_description,
                movie_id,
                seller_id
            )
            cur.execute(query, values)
            con.commit()

            print(f"""
                 <script>
                     alert("Movie Updated Successfully");
                     window.location.href="addmovie_detail.py?idd={seller_id}";
                 </script>
                 """)

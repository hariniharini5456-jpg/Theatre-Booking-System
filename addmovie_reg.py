#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

seller_id = form.getvalue("idd")

if not seller_id:
    print("<script>alert('Seller ID missing'); window.location.href='login.py';</script>")
    raise SystemExit
print("""
<!Doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Register form</title>

    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>

  <style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: Arial, sans-serif;
}

body {
    background: linear-gradient(135deg, #061326, #0b1f3a, #102d52);
    min-height: 100vh;
    padding: 20px;
    color: #eaf2ff;
}

/* Registration Form */
form {
    width: 100%;
    max-width: 500px;
    margin: 40px auto;
    padding: 35px;
    background: linear-gradient(145deg, #10233d, #0b1a2e);
    border: 1px solid rgba(96, 165, 250, 0.25);
    border-radius: 18px;
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.35);
}

/* Labels */
label {
    display: block;
    margin-top: 18px;
    margin-bottom: 7px;
    color: #dce9fb;
    font-size: 14px;
    font-weight: 600;
}

/* Inputs and Select */
input,
select {
    width: 100%;
    padding: 13px 14px;
    margin-top: 5px;
    background: #09172a;
    color: #f1f5f9;
    border: 1px solid #294563;
    border-radius: 9px;
    outline: none;
    font-size: 14px;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

input::placeholder {
    color: #8296b0;
}

input:focus,
select:focus {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
}

/* Select Options */
select option {
    background: #10233d;
    color: #ffffff;
}

/* Agreement Checkbox */
.agree {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 22px 0;
}

.agree input[type="checkbox"] {
    width: 17px;
    height: 17px;
    flex-shrink: 0;
    margin: 0;
    accent-color: #3b82f6;
    cursor: pointer;
}

.agree label {
    margin: 0;
    color: #bdcce0;
    font-size: 13px;
    font-weight: normal;
    line-height: 1.5;
    cursor: pointer;
}

/* Submit Button */
input[type="submit"] {
    width: 100%;
    padding: 14px;
    margin-top: 10px;
    background: linear-gradient(135deg, #2563eb, #0875f5);
    color: #ffffff;
    border: none;
    border-radius: 9px;
    cursor: pointer;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 0.3px;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.25);
    transition: all 0.25s ease;
}

input[type="submit"]:hover {
    background: linear-gradient(135deg, #1d4ed8, #2563eb);
    box-shadow: 0 8px 24px rgba(37, 99, 235, 0.4);
    transform: translateY(-2px);
}

input[type="submit"]:active {
    transform: translateY(0);
}

/* Mobile Responsive */
@media (max-width: 600px) {
    body {
        padding: 12px;
    }

    form {
        max-width: 100%;
        margin: 20px auto;
        padding: 24px 20px;
        border-radius: 14px;
    }

    input,
    select {
        padding: 12px;
        font-size: 14px;
    }
}

  </style>
  <body>
  <form method="post" enctype="multipart/form-data" onsubmit="return validateForm();">

    <label>Movie Title</label>
    <input type="text" id="movie_title" name="movie_title" placeholder="Enter Movie Title" />

    <label>Movie Poster</label>
    <input type="file" id="movie_poster" name="movie_poster" accept="image/*" />

    <label>Genre</label>
    <select id="genre" name="genre">
        <option value="">Select Genre</option>
        <option>Action</option>
        <option>Comedy</option>
        <option>Drama</option>
        <option>Thriller</option>
        <option>Romance</option>
        <option>Horror</option>
        <option>Sci-Fi</option>
        <option>Adventure</option>
        <option>Crime</option>
        <option>Fantasy</option>
    </select>

    <label>Language</label>
    <select id="language" name="language">
        <option value="">Select Language</option>
        <option>Tamil</option>
        <option>English</option>
        <option>Telugu</option>
        <option>Hindi</option>
        <option>Malayalam</option>
        <option>Kannada</option>
        <option>Other</option>
    </select>

    <label>Duration (Minutes)</label>
    <input type="number" id="duration" name="duration" min="1" placeholder="Enter Duration in Minutes" />

    <label>Release Date</label>
    <input type="date" id="release_date" name="release_date" />

    <label>Certificate</label>
    <select id="certificate" name="certificate">
        <option value="">Select Certificate</option>
        <option>U</option>
        <option>UA</option>
        <option>A</option>
        <option>S</option>
    </select>

    <label>Director</label>
    <input type="text" id="director" name="director" placeholder="Enter Director Name" />

    <label>Cast</label>
    <input type="text" id="cast" name="cast" placeholder="Enter Cast Names, separated by commas" />

    <label>Cast Images</label>
    <input type="file" id="cast_images" name="cast_images" accept="image/*" multiple />

    <label>Movie Description</label>
   <textarea
    id="movie_description"
    name="movie_description"
    rows="4"
    maxlength="2000"
    placeholder="Enter Movie Description"
    style="width:100%; padding:10px; margin-top:5px;
    border:1px solid #ccc; border-radius:5px;
    resize:vertical;">
</textarea>

    <div class="agree">
        <input type="checkbox" id="agree" name="agree" />
        <label for="agree">I agree that the information provided is correct.</label>
    </div>

    <input type="submit" value="Register Movie" id="submit" name="submit" />

</form> 
   <script>
function validateForm() {
    let movieTitle = document.getElementById("movie_title").value.trim();
    let moviePoster = document.getElementById("movie_poster");
    let genre = document.getElementById("genre").value;
    let language = document.getElementById("language").value;
    let duration = document.getElementById("duration").value.trim();
    let releaseDate = document.getElementById("release_date").value;
    let certificate = document.getElementById("certificate").value;
    let director = document.getElementById("director").value.trim();
    let cast = document.getElementById("cast").value.trim();
    let castImages = document.getElementById("cast_images");
    let description = document.getElementById("movie_description").value.trim();
    let agree = document.getElementById("agree").checked;

    // Movie Title
    let titlePattern = /^[A-Za-z0-9][A-Za-z0-9\s:'-]{1,98}[A-Za-z0-9]$/;

    if (movieTitle === "") {
        alert("Please enter Movie Title");
        return false;
    }

    if (movieTitle.length < 2 || movieTitle.length > 100 ||
        !titlePattern.test(movieTitle)) {
        alert("Movie Title must be 2-100 characters and contain valid characters");
        return false;
    }

    // Movie Poster
    if (moviePoster.files.length === 0) {
        alert("Please upload Movie Poster");
        return false;
    }

    let posterFile = moviePoster.files[0];
    let allowedTypes = ["image/jpeg", "image/png", "image/webp"];

    if (!allowedTypes.includes(posterFile.type)) {
        alert("Movie Poster must be JPG, PNG or WEBP");
        return false;
    }

    if (posterFile.size > 5 * 1024 * 1024) {
        alert("Movie Poster size must be less than 5 MB");
        return false;
    }

    // Genre
    if (genre === "") {
        alert("Please select Genre");
        return false;
    }

    // Language
    if (language === "") {
        alert("Please select Language");
        return false;
    }

    // Duration
    if (duration === "" || !Number.isInteger(Number(duration)) ||
        Number(duration) < 1 || Number(duration) > 600) {
        alert("Enter a valid movie duration between 1 and 600 minutes");
        return false;
    }

    // Release Date
    if (releaseDate === "") {
        alert("Please select Release Date");
        return false;
    }

    let selectedDate = new Date(releaseDate + "T00:00:00");

    if (isNaN(selectedDate.getTime())) {
        alert("Please select a valid Release Date");
        return false;
    }

    // Certificate
    if (certificate === "") {
        alert("Please select Certificate");
        return false;
    }

    // Director
    if (director === "") {
        alert("Please enter Director Name");
        return false;
    }

    if (director.length < 2 || director.length > 100) {
        alert("Director Name must contain 2-100 characters");
        return false;
    }

    // Cast
    if (cast === "") {
        alert("Please enter Cast Names");
        return false;
    }

    if (cast.length > 500) {
        alert("Cast details must not exceed 500 characters");
        return false;
    }

    // Cast Images (optional)
    if (castImages.files.length > 20) {
        alert("You can upload a maximum of 20 cast images");
        return false;
    }

    for (let i = 0; i < castImages.files.length; i++) {
        let image = castImages.files[i];

        if (!allowedTypes.includes(image.type)) {
            alert("Cast images must be JPG, PNG or WEBP");
            return false;
        }

        if (image.size > 5 * 1024 * 1024) {
            alert("Each cast image must be less than 5 MB");
            return false;
        }
    }

   // Movie Description Validation
if (description.trim() === "") {
    alert("Please enter Movie Description");
    return false;
}

if (description.length < 20) {
    alert("Movie Description must contain at least 20 characters");
    return false;
}

if (description.length > 2000) {
    alert("Movie Description must not exceed 2000 characters");
    return false;
}

    // Agreement
    if (!agree) {
        alert("Please agree before submitting");
        return false;
    }

    return true;
}
</script>
  </body>
</html>

""")

movie_title = form.getvalue("movie_title")
genre = form.getvalue("genre")
language = form.getvalue("language")
duration = form.getvalue("duration")
release_date = form.getvalue("release_date")
certificate = form.getvalue("certificate")
director = form.getvalue("director")
cast = form.getvalue("cast")
movie_description = form.getvalue("movie_description")

submit = form.getvalue("submit")

if submit == "Register Movie" and form.getvalue("movie_title"):
    # Upload Movie Poster
    poster = form["movie_poster"]
    poster_fn = ""

    if poster.filename:
        import os

        os.makedirs("uploads", exist_ok=True)

        poster_fn = os.path.basename(poster.filename)

        with open("uploads/" + poster_fn, "wb") as f:
            f.write(poster.file.read())

    # Upload Cast Images
    cast_images = form["cast_images"]
    cast_image_names = []

    if not isinstance(cast_images, list):
        cast_images = [cast_images]

    for photo in cast_images:
        if photo.filename:
            import os

            os.makedirs("uploads", exist_ok=True)

            cast_fn = os.path.basename(photo.filename)

            with open("uploads/" + cast_fn, "wb") as f:
                f.write(photo.file.read())

            cast_image_names.append(cast_fn)

    cast_images_text = ",".join(cast_image_names)

    # Temporary movie data query
    query = """
    INSERT INTO movie_reg
    (seller_id, movie_title, movie_poster, genre, language, duration,
     release_date, certificate, director, cast, cast_images,
     movie_description)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        seller_id,
        movie_title,
        poster_fn,
        genre,
        language,
        duration,
        release_date,
        certificate,
        director,
        cast,
        cast_images_text,
        movie_description
    )

    cur.execute(query, values)
    con.commit()



    print(f"""
        <script>
        alert('Movie registered successfully');
        window.location.href="addmovie_detail.py?idd={seller_id}";
        </script>
    """)
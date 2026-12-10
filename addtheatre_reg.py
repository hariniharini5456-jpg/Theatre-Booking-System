#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql,os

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

    <label>Theatre Name</label>
    <input type="text" id="theatre_name" name="theatre_name"
           placeholder="Enter Theatre Name" />

    <label>Theatre Image</label>
    <input type="file" id="theatre_image" name="theatre_image"
           accept="image/jpeg,image/png,image/webp" />

    <label>Theatre Type</label>
    <select id="theatre_type" name="theatre_type">
        <option value="">Select Theatre Type</option>
        <option value="Multiplex">Multiplex</option>
        <option value="Single Screen">Single Screen</option>
    </select>

    <label>City</label>
    <input type="text" id="city" name="city"
           placeholder="Enter City" />

    <label>Area</label>
    <input type="text" id="area" name="area"
           placeholder="Enter Area (Optional)" />

    <label>Full Address</label>
    <textarea id="full_address" name="full_address" rows="4"
              placeholder="Enter Complete Theatre Address"
              style="width:100%; padding:10px; margin-top:5px;
                     border:1px solid #ccc; border-radius:5px;
                     resize:vertical;"></textarea>

    <label>Contact Number</label>
    <input type="tel" id="contact_number" name="contact_number"
           placeholder="Enter Contact Number" maxlength="15" />

    <label>Email Address</label>
    <input type="email" id="email" name="email"
           placeholder="Enter Theatre Email Address" />

    <div class="agree">
        <input type="checkbox" id="agree" name="agree" />
        <label for="agree">
            I agree that the information provided is correct.
        </label>
    </div>

    <input type="submit" value="Register Theatre"
           id="submit" name="submit" />

</form>

<script>
function validateForm() {

    let theatreName = document.getElementById("theatre_name").value.trim();
    let theatreImage = document.getElementById("theatre_image");
    let theatreType = document.getElementById("theatre_type").value;
    let city = document.getElementById("city").value.trim();
    let area = document.getElementById("area").value.trim();
    let address = document.getElementById("full_address").value.trim();
    let contact = document.getElementById("contact_number").value.trim();
    let email = document.getElementById("email").value.trim();
    let agree = document.getElementById("agree").checked;

    // Theatre Name
    if (theatreName.length < 2 || theatreName.length > 150) {
        alert("Theatre Name must contain 2-150 characters");
        return false;
    }

    // Theatre Image
    if (theatreImage.files.length === 0) {
        alert("Please upload Theatre Image");
        return false;
    }

    let allowedTypes = ["image/jpeg", "image/png", "image/webp"];
    let image = theatreImage.files[0];

    if (!allowedTypes.includes(image.type)) {
        alert("Theatre Image must be JPG, PNG or WEBP");
        return false;
    }

    if (image.size > 5 * 1024 * 1024) {
        alert("Theatre Image must be less than 5 MB");
        return false;
    }

    // Theatre Type
    if (theatreType === "") {
        alert("Please select Theatre Type");
        return false;
    }

    // City
    if (city === "" || city.length > 100) {
        alert("Please enter a valid City");
        return false;
    }

    // Area (Optional)
    if (area.length > 150) {
        alert("Area must not exceed 150 characters");
        return false;
    }

    // Full Address
    if (address === "") {
        alert("Please enter Full Address");
        return false;
    }

    // Contact Number
    if (!/^[0-9+()\-\s]{7,15}$/.test(contact)) {
        alert("Please enter a valid Contact Number");
        return false;
    }

    // Email
    if (email === "" || email.length > 150 ||
        !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        alert("Please enter a valid Email Address");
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
""")

theatre_name = form.getvalue("theatre_name")
theatre_type = form.getvalue("theatre_type")
city = form.getvalue("city")
area = form.getvalue("area")
full_address = form.getvalue("full_address")
contact_number = form.getvalue("contact_number")
email = form.getvalue("email")

submit = form.getvalue("submit", "")
request_method = os.environ.get("REQUEST_METHOD", "")
if request_method == "POST" and submit == "Register Theatre":

    # Get theatre image
    theatre_image_fn = ""

    if "theatre_image" in form:
        theatre_image = form["theatre_image"]

        if theatre_image.filename:
            os.makedirs("uploads", exist_ok=True)

            theatre_image_fn = os.path.basename(theatre_image.filename)

            with open(os.path.join("uploads", theatre_image_fn), "wb") as f:
                f.write(theatre_image.file.read())

    # Insert theatre details
    query = """
        INSERT INTO add_theatres
        (seller_id, theatre_name, theatre_image, theatre_type, city,
         area, full_address, contact_number, email)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        seller_id,
        theatre_name,
        theatre_image_fn,
        theatre_type,
        city,
        area if area else None,
        full_address,
        contact_number,
        email
    )

    cur.execute(query, values)
    con.commit()

    print(f"""
    <script>
        alert('Theatre registered successfully!');
        window.location.href = 'addtheare_detail.py?idd={seller_id}';
    </script>
    """)
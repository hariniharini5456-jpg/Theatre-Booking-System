#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()
seller_id = form.getfirst('idd', '')

print("""

<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>user</title>
     <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <style>
    
     
/* ==============================
   MOVIEX PREMIUM REGISTRATION
================================ */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: "Poppins", "Segoe UI", Arial, sans-serif;
}

:root {
    --primary: #1677ff;
    --cyan: #13c8f3;
    --dark: #071120;
    --card: #0d1b30;
    --field: #12253e;
    --border: #2a4668;
    --white: #f5f8ff;
    --muted: #9aadc7;
}

html {
    min-height: 100%;
    background: var(--dark);
}

body {
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 35px 16px;

    background:
        radial-gradient(
            circle at 90% 10%,
            rgba(19, 200, 243, 0.13),
            transparent 32%
        ),
        radial-gradient(
            circle at 5% 90%,
            rgba(22, 119, 255, 0.16),
            transparent 38%
        ),
        var(--dark);

    color: var(--white);
}

/* MAIN REGISTRATION FORM */

body > form {
    width: 100%;
    max-width: 570px;
    padding: 38px;

    background: linear-gradient(
        145deg,
        #10213a,
        #0a1629
    );

    border: 1px solid rgba(88, 151, 218, 0.30);
    border-radius: 25px;

    box-shadow:
        0 25px 65px rgba(0, 0, 0, 0.38),
        0 0 35px rgba(22, 119, 255, 0.07);
}

/* HEADING */

body > form h1 {
    margin-bottom: 10px;

    color: var(--white);
    text-align: center;
    font-size: clamp(28px, 5vw, 36px);
    font-weight: 800;
    letter-spacing: -1px;
}

body > form p {
    margin-bottom: 30px;

    color: var(--muted);
    text-align: center;
    font-size: 14px;
    line-height: 1.7;
}

/* INPUT SPACING */

.input-box {
    position: relative;
    width: 100%;
    margin-bottom: 18px;
}

/* INPUT ICONS */

.input-box i {
    position: absolute;
    left: 17px;
    top: 50%;
    transform: translateY(-50%);

    color: var(--cyan);
    font-size: 16px;
    pointer-events: none;

    transition: color 0.2s ease;
}

/* INPUTS, SELECT AND TEXTAREA */

.input-box input,
.input-box select,
.input-box textarea {
    display: block;
    width: 100%;
    min-height: 53px;
    padding: 14px 15px 14px 47px;

    color: var(--white);
    background: var(--field);

    border: 1px solid var(--border);
    border-radius: 13px;
    outline: none;

    font-size: 13px;
    line-height: 1.5;

    box-shadow: none;

    transition:
        border-color 0.2s ease,
        background-color 0.2s ease,
        box-shadow 0.2s ease;
}

/* ADDRESS FIELD */

.input-box textarea {
    min-height: 95px;
    resize: vertical;
}

/* PLACEHOLDERS */

.input-box input::placeholder,
.input-box textarea::placeholder {
    color: #94a7c1;
    opacity: 1;
}

/* DROPDOWN */

.input-box select {
    color: #c0cde0;
    cursor: pointer;
}

.input-box select option {
    color: #172235;
    background: #ffffff;
}

/* FOCUS EFFECT */

.input-box input:focus,
.input-box select:focus,
.input-box textarea:focus {
    background: #152b47;
    border-color: var(--cyan);

    box-shadow: 0 0 0 3px rgba(19, 200, 243, 0.10);
}

.input-box:focus-within i {
    color: #ffffff;
}

/* FILE UPLOAD */

.file-box {
    margin: 20px 0;
    color: var(--white);
    font-size: 13px;
}

.file-box label {
    display: block;
    margin-bottom: 10px;

    color: #dce7f7;
    font-size: 13px;
    font-weight: 600;
}

.file-box input {
    display: block;
    width: 100%;
    padding: 10px;

    color: var(--muted);
    background: var(--field);

    border: 1px solid var(--border);
    border-radius: 12px;

    font-size: 12px;
}

.file-box input::file-selector-button {
    padding: 9px 12px;
    margin-right: 10px;

    color: #ffffff;
    background: #234873;

    border: 0;
    border-radius: 8px;

    font-weight: 600;
    cursor: pointer;
}

.file-box input::file-selector-button:hover {
    background: #30619a;
}

/* CHECKBOX */

.checkbox-box {
    display: flex;
    align-items: flex-start;
    gap: 10px;

    margin: 20px 0;

    color: #bdcce0;
    font-size: 12px;
    line-height: 1.7;
}

.checkbox-box input {
    width: 16px;
    height: 16px;
    margin-top: 3px;

    flex-shrink: 0;
    accent-color: var(--cyan);
    cursor: pointer;
}

.checkbox-box label {
    cursor: pointer;
}

/* REGISTER BUTTON */

input.btn {
    display: block;
    width: 100%;
    min-height: 53px;
    padding: 14px 20px;

    color: #ffffff;
    background: linear-gradient(
        110deg,
        #1677ff,
        #087fff 45%,
        #13c8f3
    );

    border: none;
    border-radius: 13px;

    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.3px;

    cursor: pointer;

    box-shadow: 0 9px 25px rgba(22, 119, 255, 0.20);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease,
        filter 0.2s ease;
}

input.btn:hover {
    color: #ffffff;
    filter: brightness(1.08);
    transform: translateY(-2px);

    box-shadow: 0 13px 30px rgba(22, 119, 255, 0.30);
}

input.btn:active {
    transform: scale(0.99);
}

input.btn:focus-visible {
    outline: 2px solid var(--cyan);
    outline-offset: 4px;
}

/* MOBILE RESPONSIVE */

@media screen and (max-width: 600px) {
    body {
        padding: 15px 10px;
        align-items: flex-start;
    }

    body > form {
        width: 100%;
        max-width: 100%;
        padding: 27px 19px;
        border-radius: 20px;
    }

    body > form h1 {
        font-size: 29px;
    }

    body > form p {
        margin-bottom: 25px;
        font-size: 13px;
    }

    .input-box {
        margin-bottom: 16px;
    }

    .input-box input,
    .input-box select,
    .input-box textarea {
        font-size: 13px;
    }

    .file-box {
        margin: 17px 0;
    }

    .checkbox-box {
        font-size: 11.5px;
    }

    input.btn {
        min-height: 51px;
        font-size: 14px;
    }
}

/* ACCESSIBILITY */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        transition: none !important;
    }
}

  </style>
  <body>
   <form method="post"
      enctype="multipart/form-data"
      onsubmit="return validateForm();">
      <h1>create Seller account</h1>
     

      <div class="input-box">
        <i class="fa-solid fa-shop"></i>
        <input
          type="text"
          id="username"
          name="username"
          placeholder="Enter User Name" />
      </div>

     

      <div class="input-box">
        <i class="fa-solid fa-envelope"></i>
        <input
          type="email"
          id="email"
          name="email"
          placeholder="Enter Business Email" />
      </div>

      <div class="input-box">
        <i class="fa-solid fa-phone"></i>
        <input
          type="tel"
          id="phone"
          name="phone"
          placeholder="Enter Business Phone Number" />
      </div>

      <div class="input-box">
        <i class="fa-solid fa-map"></i>
        <input type="text" id="state" name="state" placeholder="Enter State" />
      </div>

      <div class="input-box">
        <i class="fa-solid fa-city"></i>
        <input type="text" id="city" name="city" placeholder="Enter City" />
      </div>

      <div class="input-box">
        <i class="fa-solid fa-location-pin"></i>
        <input
          type="text"
          id="pincode"
          name="pincode"
          placeholder="Enter Pincode" />
      </div>

    



      <div class="file-box">
        <label>Upload Shop Logo</label>
        <input type="file" id="shop_logo" name="shop_logo" />
      </div>

      <div class="checkbox-box">
        <input type="checkbox" id="agree" />
        <label for="agree">
          I certify that the information provided is accurate.
        </label>
      </div>

      <input type="submit" class="btn"

       name="register_btn"
               id="register_btn"
               value="register_btn">



    </div>

    </form>
    <script>
            function validateForm(){

          let userName = document.getElementById("username").value.trim();
          let email = document.getElementById("email").value.trim();
          let phone = document.getElementById("phone").value.trim();
          let state = document.getElementById("state").value.trim();
          let city = document.getElementById("city").value.trim();
          let pincode = document.getElementById("pincode").value.trim();
          let agree = document.getElementById("agree").checked;

          if(userName === ""){
              alert("Please enter user name");
              return false;
          }

         

          if(email===""){
              alert("Please enter email");
              return false;
          }

          if(!/^\S+@\S+\.\S+$/.test(email)){
              alert("Please enter valid email");
              return false;
          }

          if(!/^[0-9]{10}$/.test(phone)){
              alert("Please enter valid 10 digit phone number");
              return false;
          }

          if(state===""){
              alert("Please enter state");
              return false;
          }

          if(city===""){
              alert("Please enter city");
              return false;
          }

          if(!/^[0-9]{6}$/.test(pincode)){
              alert("Please enter valid 6 digit pincode");
              return false;
          }

        

   }
  </script>

  </body>
</html>

""")
user_name = form.getvalue("username")
email = form.getvalue("email")
phone = form.getvalue("phone")
state = form.getvalue("state")
city = form.getvalue("city")
pincode = form.getvalue("pincode")

register = form.getvalue("register_btn")

if register is not None:
    import os

    photo = form["shop_logo"]
    fn = ""

    if photo.filename:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        upload_dir = os.path.join(base_dir, "uploads")
        os.makedirs(upload_dir, exist_ok=True)

        fn = os.path.basename(photo.filename)
        file_path = os.path.join(upload_dir, fn)

        with open(file_path, "wb") as f:
            f.write(photo.file.read())

    query = """
        INSERT INTO seller
        (username, email, phone, state, city, pincode,
         shop_logo, status, password)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        user_name,
        email,
        phone,
        state,
        city,
        pincode,
        fn,
        "Pending",
        None
    )

    cur.execute(query, values)
    con.commit()

    print("""
        <script>
        alert('Registration Successful! Please wait for admin approval.');
        window.location.href="login.py";
        </script>
    """)
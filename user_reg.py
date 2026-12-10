#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql,os

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()


print("""
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <style>
      .register-container {
        display: flex;
        min-height: 100vh;
        background: #000;
      }
      .left-panel {
       background-image: url(img/regi.jpeg);
        background-size: cover;
        position: relative;
        overflow: hidden;
        width: 50%;
        min-height:100vh;
        background-position: center;
        background-repeat: no-repeat;
        padding-left: 100px;
        padding-right: 100px;
        
      }

      .left-bg {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }

      .left-content {
        position: absolute;
        top: 50px;
        left: 40px;
        color: white;
        z-index: 2;
      }

      .movie-logo {
        font-size: 55px;
        font-weight: 800;
        margin-bottom: 5px;
      }

      .movie-logo span {
        color: #ff2d2d;
      }

      .movie-tagline {
        font-size: 14px;
        letter-spacing: 2px;
        margin-bottom: 50px;
      }

      .premium-title {
        font-size: 30px;
        font-weight: bold;
        line-height: 1.2;
        margin-bottom: 40px;
      }

      .premium-title span {
        color: #ff2d2d;
      }

      .feature-item {
        margin-bottom: 30px;
      }

      .feature-item h4 {
        color: white;
        font-size: 24px;
        margin-bottom: 8px;
      }

      .feature-item p {
        color: #d0d0d0;
        font-size: 16px;
        line-height: 1.5;
      }
      .left-panel {
        width: 35%;
      }

      .left-panel img {
        width: 100%;
        height: 100%;
        object-fit: cover;
      }

      .right-panel {
        width: 65%;
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 30px;
      }

      .register-box {
        width: 100%;
        max-width: 950px;
        background: #0a0a0a;
        border: 2px solid #ff2d2d;
        border-radius: 25px;
        padding: 40px;
      }
      .register-box h1 {
        color: #ffffff;
        font-size: 60px;
        font-weight: 800;
      }

      .register-box h1 span {
        color: #ff2d2d;
      }

      .section-title {
        color: #ffffff;
        font-size: 24px;
        font-weight: 700;
        letter-spacing: 1px;
        margin: 25px 0 15px;
      }

      .subtitle {
        color: #d9d9d9;
        font-size: 18px;
      }
      .form-row {
        display: flex;
        gap: 15px;
        margin-bottom: 15px;
      }

      .form-row input,
      .form-row select {
        flex: 1;
      }

      input,
      select {
        width: 100%;
        height: 55px;
        background: #131212;
        border: 1px solid #121111;
        border-radius: 12px;
        color: white;
        padding: 0 15px;
      }

      .full-width {
        margin-top: 15px;
      }

      .register-btn {
        width: 100%;
        height: 60px;
        border: none;
        border-radius: 12px;
        background: linear-gradient(to right, #ff1a1a, #ff3d3d);
        color: white;
        font-size: 22px;
        font-weight: bold;
      }

      .social-btn {
        border: 1px solid white;
        color: white;
        border-radius: 30px;
        padding: 8px 20px;
        background: transparent;
      }

      .social-btn:hover {
        background: white;
        color: red;
      }
      .or {
        display: flex;
        align-items: center;
        margin: 25px 0;
        color: #fdfbfb;
      }

      .or::before,
      .or::after {
        content: "";
        flex: 1;
        height: 1px;
        background: rgb(247, 245, 245);
      }

      .or span {
        margin: 0 15px;
      }

      .select-btn {
        width: 100%;
        padding: 18px;
        border: none;
        border-radius: 10px;
        background: #ef4444;
        color: white;
        font-size: 24px;
        font-weight: 700;
        margin-top: 20px;
      }

      .select-btn:hover {
        background: #dc2626;
      }

      hr {
        border-color: rgba(255, 255, 255, 0.15);
      }
      .movie-body {
        max-height: 80vh;
        overflow: hidden;
        padding: 20px !important;
      }
      .login-box {
        background: #111827;
        border-radius: 25px;
        padding: 40px;
        border: 1px solid #2b2b2b;
      }

      .login-title {
        text-align: center;
        color: white;
        font-weight: 700;
        margin-bottom: 30px;
      }

      .input-box {
        position: relative;
        margin-bottom: 20px;
      }

      .input-box input {
        width: 100%;
        height: 65px;
        background: transparent;
        border: 2px solid #3a3a3a;
        border-radius: 15px;
        padding-left: 60px;
        padding-right: 60px;
        color: white;
        font-size: 18px;
      }

      .input-box i {
        position: absolute;
        top: 22px;
        color: #bdbdbd;
        font-size: 20px;
      }

      .input-box .fa-user,
      .input-box .fa-lock {
        left: 22px;
      }

      .eye-icon {
        right: 22px;
        cursor: pointer;
      }

      .forgot {
        text-align: right;
        margin-bottom: 25px;
      }

      .forgot a {
        color: #d1d5db;
        text-decoration: none;
      }

      .login-btn {
        width: 100%;
        height: 65px;
        background: #ef1c25;
        border: none;
        border-radius: 15px;
        color: white;
        font-size: 24px;
        font-weight: 700;
      }

      .register-text {
        text-align: center;
        margin-top: 25px;
        color: white;
      }

      .register-text a {
        color: #ef1c25;
        text-decoration: none;
        font-weight: bold;
      }

      .close-btn {
        position: absolute;
        right: 25px;
        top: 25px;
      }

      .terms {
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 15px 0;
        font-size: 14px;
        color: #d1d1d1;
      }

      .terms input {
        width: 18px;
        height: 18px;
        cursor: pointer;
      }

      .terms label {
        cursor: pointer;
        line-height: 1.5;
      }

      .terms span {
        color: #ff4d6d;
        font-weight: 600;
      }

      .terms span:hover {
        text-decoration: underline;
      }
    </style>
  </head>
  <body>
  <form method="post" enctype="multipart/form-data">
    <div class="register-container">
      <!-- LEFT PANEL -->

      <div class="left-panel">
      

        <div class="left-content">
          <h1 class="movie-logo">Movie<span>X</span></h1>

          <p class="movie-tagline">YOUR MOVIE EXPERIENCE</p>

          <h2 class="premium-title">
            Your Premium <br />
            Movie <span>Experience</span>
          </h2>

          <div class="feature-item">
            <h4> Exclusive Offers</h4>
          </div>

          <div class="feature-item">
            <h4>Premium Experience</h4>
          </div>

          <div class="feature-item">
            <h4> Easy & Fast Booking</h4>
          </div>
        </div>
      </div>

      <!-- RIGHT PANEL -->

      <div class="right-panel">
        <div class="register-box">
          <h1>Create <span>Account</span></h1>

          <p class="subtitle">Fill in the details to get started</p>

          <div class="red-line"></div>

          <!-- PERSONAL DETAILS -->

          <h4 class="section-title">PERSONAL DETAILS</h4>

          <div class="form-row">
            <input type="text" placeholder=" Full Name" id="fullname" name="fullname" />
          </div>
          <div class="form-row">
            <input type="email" placeholder="Email Address" id="email" name="email" />
          </div>
          <div class="form-row">
            <input type="tel" placeholder="Mobile Number" id="number" name="number">
            <input type="date" 
            id="date_of_birth"
            name="date_of_birth"/>
          </div>

          <!-- ACCOUNT DETAILS -->
          <h4 class="section-title">ACCOUNT DETAILS</h4>

          <div class="form-row">
            <input type="text" placeholder="Username" id="username" name="username" />
            <input type="password" placeholder="Password" id="password" name="password" />
          </div>

          <input
            type="password"
            placeholder="Confirm Password"
            id="confirmPassword"  name="confirmpassword"/>

          <!-- PREFERENCES -->
          <h4 class="section-title">PREFERENCES</h4>

          <div class="form-row">
            <select id="gender" name="gender">
              <option>Gender</option>
              <option>Male</option>
              <option>Female</option>
            </select>

            <select id="language" name="language">
              <option>Language</option>
              <option>Tamil</option>
              <option>English</option>
            </select>
          </div>

          <select class="full-width" id="genre" name="genre">
            <option>Favourite Movie Genre</option>
            <option>Action</option>
            <option>Thriller</option>
            <option>Comedy</option>
          </select>

          <!-- LOCATION -->
          <h4 class="section-title">LOCATION</h4>

          <div class="form-row">
            <select id="state" name="state">
              <option>State</option>
              <option>tamilnadu</option>
              <option>kerala</option>
              <option>Andra</option>
              <option>kannada</option>
              <option>telungana</option>
              <option>delhi</option>
            </select>

            <select id="city" name="city">
              <option>City</option>
              <option>Coimbatore</option>
              <option>chennai</option>
              <option>madurai</option>
              <option>selam</option>
              <option>Tirunelvi</option>
              <option>thiruchi</option>
              <option>pollachi</option>
              <option>karur</option>
              <option>erode</option>
            </select>
          </div>

          <div class="terms">
            <input type="checkbox" id="terms" name="terms" />

            <label id="terms" value = "1" type= "checkbox">
              I agree to the
              <span>Terms of Service</span>
              and
              <span>Privacy Policy</span>
            
            </label>
          </div>
          
          
         
<input
    type="submit"
    name="register"
    class="register-btn"
    value="Register Now"
    onclick="return validateForm();"
/>

<script>
function validateForm() {
    let fullname = document.getElementById("fullname").value.trim();
    let email = document.getElementById("email").value.trim();
    let number = document.getElementById("number").value.trim();
    let username = document.getElementById("username").value.trim();
    let password = document.getElementById("password").value;
    let confirmPassword = document.getElementById("confirmPassword").value;

    let gender = document.getElementById("gender").value;
    let language = document.getElementById("language").value;
    let genre = document.getElementById("genre").value;
    let state = document.getElementById("state").value;
    let city = document.getElementById("city").value;
    let terms = document.getElementById("terms");

    if (fullname.length < 3) {
        alert("Enter a valid Full Name");
        return false;
    }

    if (!email.includes("@")) {
        alert("Enter a valid Email");
        return false;
    }

    if (!/^[9876]\d{9}$/.test(number)) {
        alert("Mobile Number must start with 9, 8, 7, or 6 and contain exactly 10 digits");
        return false;
    }

    if (!/^[A-Za-z0-9_.]{6,20}$/.test(username)) {
        alert("Username must be 6-20 characters and contain only letters, numbers, underscore(_) and dot(.)");
        return false;
    }

    if (!/^(?=.*[A-Za-z])(?=.*\d).{6,}$/.test(password)) {
        alert("Password must contain letters and numbers");
        return false;
    }

    if (password !== confirmPassword) {
        alert("Passwords do not match");
        return false;
    }

    if (gender === "Gender") {
        alert("Please select Gender");
        return false;
    }

    if (language === "Language") {
        alert("Please select Language");
        return false;
    }

    if (genre === "Favourite Movie Genre") {
        alert("Please select Favourite Movie Genre");
        return false;
    }

    if (state === "State") {
        alert("Please select State");
        return false;
    }

    if (city === "City") {
        alert("Please select City");
        return false;
    }

    if (!terms.checked) {
        alert("Please accept Terms and Privacy Policy");
        return false;
    }

    return true;
}
</script>

  </body>
</html>

""")
fullname = form.getvalue("fullname")
email = form.getvalue("email")
mobile_number = form.getvalue("number")
date_of_birth = form.getvalue("date_of_birth")
username = form.getvalue("username")
password = form.getvalue("password")
gender = form.getvalue("gender")
language = form.getvalue("language")
genre = form.getvalue("genre")
state = form.getvalue("state")
city = form.getvalue("city")
terms = form.getvalue("terms")
register = form.getvalue("register")

if register is not None:

    query = """
        INSERT INTO userlogin
        (
            full_name,
            email,
            mobile,
            date_of_birth,
            username,
            password_hash,
            gender,
            language,
            preferred_genre,
            state,
            city,
            terms_accepted
        )
        VALUES
        (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s
        )
    """

    values = (
        fullname,
        email,
        mobile_number,
        date_of_birth,
        username,
        password,
        gender,
        language,
        genre,
        state,
        city,
        terms
    )

    cur.execute(query, values)
    con.commit()

    print("""
        <script>
        alert('Registration Successful');
        window.location.href="login.py";
        </script>
    """)
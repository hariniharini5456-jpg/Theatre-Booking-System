#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import cgi
import cgitb
import pymysql

cgitb.enable()

# =========================================================
# FORM
# =========================================================

form = cgi.FieldStorage()

email = form.getvalue("loginemail")
password = form.getvalue("loginpassword")
submit = form.getvalue("submit")


# =========================================================
# DATABASE
# =========================================================

con = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="theatre"
)

cur = con.cursor()


# =========================================================
# LOGIN CHECK
# =========================================================

login_success = False
user_id = None


if submit is not None:

    if email and password:

        sql = """
            SELECT user_id
            FROM userlogin
            WHERE email=%s
            AND password_hash=%s
        """

        cur.execute(sql, (email, password))

        result = cur.fetchone()

        if result:

            user_id = result[0]
            login_success = True


# =========================================================
# LOGIN SUCCESS
# =========================================================

if login_success:

    # IMPORTANT:
    # Headers MUST come before HTML.

    print("Content-Type: text/html")
    print("Set-Cookie: moviex_user_id={}; Path=/".format(user_id))
    print()

    print("""
    <!DOCTYPE html>

    <html>

    <head>

        <meta charset="UTF-8">

        <title>Login Success</title>

    </head>

    <body>

        <script>

            alert("Login Success");

            window.location.href="profile.py";

        </script>

    </body>

    </html>
    """)

    raise SystemExit


# =========================================================
# LOGIN PAGE
# =========================================================

print("Content-Type: text/html")
print()


print("""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>Login</title>


<link
rel="stylesheet"
href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">


<script
src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">
</script>


<link
rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">


<style>

body{

    background:#0f172a;

    min-height:100vh;

    display:flex;

    justify-content:center;

    align-items:center;

}


.login-box {

    background:#111827;

    border-radius:25px;

    padding:40px;

    border:1px solid #2b2b2b;

    width:450px;

}


.login-title {

    text-align:center;

    color:white;

    font-weight:700;

    margin-bottom:30px;

}


.input-box {

    position:relative;

    margin-bottom:20px;

}


.input-box input {

    width:100%;

    height:65px;

    background:transparent;

    border:2px solid #3a3a3a;

    border-radius:15px;

    padding-left:60px;

    padding-right:60px;

    color:white;

    font-size:18px;

}


.input-box i {

    position:absolute;

    top:22px;

    color:#bdbdbd;

    font-size:20px;

}


.input-box .fa-user,
.input-box .fa-lock {

    left:22px;

}


.eye-icon {

    right:22px;

    cursor:pointer;

}


.forgot {

    text-align:right;

    margin-bottom:25px;

}


.forgot a {

    color:#d1d5db;

    text-decoration:none;

}


.login-btn {

    width:100%;

    height:65px;

    background:#ef1c25;

    border:none;

    border-radius:15px;

    color:white;

    font-size:24px;

    font-weight:700;

}


.register-text{

    text-align:center;

    margin-top:20px;

    color:white;

}


.register-text a{

    color:#ef1c25;

    text-decoration:none;

    font-weight:bold;

}


</style>

</head>


<body>


<form method="post"
      onsubmit="return validateLogin();">


<div class="login-box">


<h2 class="login-title">

WELCOME BACK

</h2>


<div class="input-box">


<i class="fa-solid fa-user"></i>


<input
type="email"
id="loginemail"
name="loginemail"
placeholder="Email Address">


</div>


<div class="input-box">


<i class="fa-solid fa-lock"></i>


<input
type="password"
id="loginpassword"
name="loginpassword"
placeholder="Password">


<i
class="fa-solid fa-eye eye-icon"
onclick="togglePassword()">
</i>


</div>


<div class="forgot">

<a href="user_forgetpassword.py">

Forgot Password?

</a>

</div>


<input
type="submit"
name="submit"
class="login-btn"
value="Login Now">


<p class="register-text">

Don't have an account?

<a href="user_reg.py">

REGISTER

</a>

</p>


</div>


</form>


<script>


function validateLogin(){

    let email =
    document.getElementById("loginemail").value.trim();


    let password =
    document.getElementById("loginpassword").value;


    if(email === ""){

        alert("Please enter Email Address");

        return false;

    }


    let emailPattern =
    /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;


    if(!emailPattern.test(email)){

        alert("Enter a valid Email Address");

        return false;

    }


    if(password === ""){

        alert("Please enter Password");

        return false;

    }


    return true;

}


function togglePassword(){

    let passwordField =
    document.getElementById("loginpassword");


    if(passwordField.type === "password"){

        passwordField.type = "text";

    }

    else{

        passwordField.type = "password";

    }

}


</script>


</body>

</html>
""")
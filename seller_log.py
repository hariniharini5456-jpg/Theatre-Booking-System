#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

print("""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>

     <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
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
    font-family: "Inter", "Segoe UI", Arial, sans-serif;
}

body {
    background: linear-gradient(135deg, #eef4ff 0%, #f5f7fc 50%, #e8efff 100%);
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding: 24px;
}

/* Premium Login Card */
.login-container {
    width: 100%;
    max-width: 420px;
    background: rgba(255, 255, 255, 0.97);
    padding: 38px 34px;
    border: 1px solid #e5eaf3;
    border-radius: 20px;
    box-shadow:
        0 20px 55px rgba(30, 64, 120, 0.10),
        0 4px 12px rgba(30, 64, 120, 0.04);
    transition: box-shadow 0.3s ease;
}

.login-container:hover {
    box-shadow:
        0 24px 65px rgba(30, 64, 120, 0.14),
        0 5px 15px rgba(30, 64, 120, 0.05);
}

/* Heading */
.login-container h2 {
    text-align: center;
    margin-bottom: 32px;
    color: #172b4d;
    font-size: 29px;
    font-weight: 750;
    letter-spacing: -0.8px;
}

.login-container h2::after {
    content: "";
    display: block;
    width: 44px;
    height: 4px;
    margin: 12px auto 0;
    border-radius: 10px;
    background: linear-gradient(90deg, #2563eb, #60a5fa);
}

/* Input Fields */
.input-group {
    display: block;
    margin-bottom: 22px;
}

.input-group label {
    display: block;
    margin-bottom: 9px;
    color: #344563;
    font-size: 14px;
    font-weight: 650;
}

.input-group input {
    display: block;
    width: 100%;
    height: 49px;
    padding: 0 15px;
    border: 1px solid #dce3ef;
    border-radius: 10px;
    background: #f9fbff;
    color: #172b4d;
    font-size: 14px;
    outline: none;
    transition: border-color 0.25s ease,
                box-shadow 0.25s ease,
                background 0.25s ease;
}

.input-group input::placeholder {
    color: #9aa8bd;
}

.input-group input:hover {
    border-color: #b7c9e8;
}

.input-group input:focus {
    background: #ffffff;
    border-color: #3b82f6;
    box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.12);
}

/* Validation Messages */
.error {
    color: #dc2626;
    font-size: 12px;
    margin-top: 6px;
    line-height: 1.5;
}

/* Login Button */
#login {
    display: block;
    width: 100%;
    height: 49px;
    margin-top: 5px;
    border: none;
    border-radius: 10px;
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    color: #ffffff;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.3px;
    box-shadow: 0 7px 16px rgba(37, 99, 235, 0.22);
    cursor: pointer;
    transition: transform 0.2s ease,
                box-shadow 0.2s ease,
                background 0.2s ease;
}

#login:hover {
    background: linear-gradient(135deg, #1d4ed8, #1e40af);
    box-shadow: 0 10px 22px rgba(37, 99, 235, 0.30);
    transform: translateY(-2px);
}

#login:active {
    transform: translateY(0);
}

/* Forgot Password */
.login-container > form > a {
    display: block;
    width: fit-content;
    margin: 2px 0 22px auto;
    color: #2563eb;
    font-size: 13px;
    font-weight: 600;
    text-decoration: none;
    transition: color 0.2s ease;
}

.login-container > form > a:hover {
    color: #1e40af;
    text-decoration: underline;
}

/* Registration Footer */
.footer {
    text-align: center;
    margin-top: 8px;
    padding-top: 20px;
    border-top: 1px solid #edf0f6;
}

.footer p {
    margin: 0;
    color: #718096;
    font-size: 13px;
    line-height: 1.7;
}

.footer a {
    color: #2563eb;
    font-weight: 700;
    text-decoration: none;
    transition: color 0.2s ease;
}

.footer a:hover {
    color: #1e40af;
    text-decoration: underline;
}

/* Mobile Responsive */
@media (max-width: 480px) {
    body {
        padding: 16px;
    }

    .login-container {
        max-width: 100%;
        padding: 30px 23px;
        border-radius: 16px;
    }

    .login-container h2 {
        font-size: 26px;
        margin-bottom: 28px;
    }

    .input-group input {
        height: 47px;
        font-size: 14px;
    }

    #login {
        height: 47px;
    }
}

</style>
</head>""")
print(f"""

<body>

<div class="login-container">
    <h2> Seller Login  </h2>

    <form id="loginForm" method="post">

        <div class="input-group">
            <label>Email</label>
            <input type="email" name="email" id="email" placeholder="Enter Email">
            <div class="error" id="emailError"></div>
        </div>

        <div class="input-group">
            <label>Password</label>
            <input type="password" name="password" id="password" placeholder="Enter Password">
            <div class="error" id="passwordError"></div>
        </div>


         <input type="submit" class="btn btn-success"  name="login" id="login" value="login"><br><br>


            <a href="movieforgetpassword.py">Forgot Password?</a>
             <div class="footer">
            <p>Don't have an account? <a href="sellermovie_reg.py">Register</a></p>
        </div>
      </div>




    </form>
</div>""")
print("""

<script>
document.getElementById("loginForm").addEventListener("submit", function(e){



    let email = document.getElementById("email").value.trim();
    let password = document.getElementById("password").value.trim();

    let emailError = document.getElementById("emailError");
    let passwordError = document.getElementById("passwordError");

    emailError.innerHTML = "";
    passwordError.innerHTML = "";

    let valid = true;



    if(email === ""){
        emailError.innerHTML = "Email is required";
        valid = false;
    }
    else if(!emailPattern.test(email)){
        emailError.innerHTML = "Enter a valid email";
        valid = false;
    }




if(password === ""){
    passwordError.innerHTML = "Password is required";
    valid = false;
}


});
</script>

</body>
</html>
      """)

email = form.getvalue('email')
password = form.getvalue('password')
login = form.getvalue('login')

if login is not None:

    q = """
    SELECT seller_id
    FROM seller
    WHERE email = %s AND password = %s
    """

    cur.execute(q, (email, password))
    b = cur.fetchone()

    if b:
        print(f"""
        <script>
        alert('Login Successful');
        window.location.href='dashboard.py?idd={b[0]}';
        </script>
        """)
    else:
        print("""
        <script>
        alert('Invalid Email or Password');
        </script>
        """)

#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

print("Content-type: text/html\r\n\r\n")

import cgi
import cgitb
import pymysql

cgitb.enable()

con = pymysql.connect(
    host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    port=4000,
    user="2dB7XNUtMN68E8N.root",
    password="YOUR_TIDB_PASSWORD",
    database="theatre_booking",
    ssl={"ca": "YOUR_CA_CERT_PATH"}
)

cur = con.cursor()

form = cgi.FieldStorage()

# Get login form values
email = form.getvalue("email")
password = form.getvalue("password")
login = form.getvalue("login")
role = form.getvalue("role")
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>MovieX Login</title>

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css">

<link rel="stylesheet"
href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">

<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: "Inter", "Segoe UI", Arial, sans-serif;
}

body {
    background: linear-gradient(135deg, #0f172a, #1e293b, #111827);
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding: 24px;
}

.login-container {
    width: 100%;
    max-width: 430px;
    background: #ffffff;
    padding: 38px 34px;
    border-radius: 20px;
    box-shadow: 0 20px 55px rgba(0,0,0,0.25);
}

.logo {
    text-align: center;
    font-size: 30px;
    font-weight: 800;
    color: #ef1c25;
    margin-bottom: 8px;
}

.login-container h2 {
    text-align: center;
    margin-bottom: 25px;
    color: #172b4d;
    font-size: 26px;
    font-weight: 750;
}

.role-switch {
    display: flex;
    background: #f1f5f9;
    padding: 5px;
    border-radius: 12px;
    margin-bottom: 28px;
}


    .role-switch button {
    flex: 1;
    width: auto;
    border: none;
    padding: 12px 5px;
    border-radius: 9px;
    background: transparent;
    color: #64748b;
    font-weight: 700;
    font-size: 13px;
    cursor: pointer;
    transition: 0.3s;
}

.role-switch button.active {
    background: #ef1c25;
    color: white;
    box-shadow: 0 4px 12px rgba(239,28,37,0.2);
}

.input-group {
    display: block;
    margin-bottom: 20px;
}

.input-group label {
    display: block;
    margin-bottom: 9px;
    color: #344563;
    font-size: 14px;
    font-weight: 650;
}

.input-group input {
    width: 100%;
    height: 49px;
    padding: 0 15px;
    border: 1px solid #dce3ef;
    border-radius: 10px;
    background: #f9fbff;
    outline: none;
    transition: 0.25s;
}

.input-group input:focus {
    background: white;
    border-color: #ef1c25;
    box-shadow: 0 0 0 4px rgba(239,28,37,0.1);
}

.error {
    color: #dc2626;
    font-size: 12px;
    margin-top: 6px;
}

#login {
    width: 100%;
    height: 49px;
    margin-top: 5px;
    border: none;
    border-radius: 10px;
    background: linear-gradient(135deg, #ef1c25, #c81019);
    color: white;
    font-size: 15px;
    font-weight: 700;
    cursor: pointer;
    transition: 0.2s;
}

#login:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(239,28,37,0.25);
}

.forgot {
    display: block;
    text-align: right;
    margin: 18px 0;
    font-size: 13px;
    color: #ef1c25;
    text-decoration: none;
    font-weight: 600;
}

.footer {
    text-align: center;
    margin-top: 20px;
    padding-top: 20px;
    border-top: 1px solid #edf0f6;
    color: #718096;
    font-size: 13px;
}

.footer a {
    color: #ef1c25;
    font-weight: 700;
    text-decoration: none;
}

</style>
</head>
""")
print("""
<body>

<div class="login-container">

    <div class="logo">
        <i class="fa-solid fa-film"></i> MovieX
    </div>

    <h2 id="loginTitle">User Login</h2>

  <div class="role-switch">

    <button type="button" id="userBtn" class="active"
    onclick="switchRole('user')">
        <i class="fa-solid fa-user"></i> User
    </button>

    <button type="button" id="sellerBtn"
    onclick="switchRole('seller')">
        <i class="fa-solid fa-store"></i> Seller
    </button>

    <button type="button" id="adminBtn"
    onclick="switchRole('admin')">
        <i class="fa-solid fa-shield-halved"></i> Admin
    </button>

</div>

    <form id="loginForm" method="post">

        <input type="hidden" name="role" id="role" value="user">

        <div class="input-group">
            <label>Email</label>
          <input type="text" name="email" id="email"
            placeholder="Enter your email" required>

            <div class="error" id="emailError"></div>
        </div>

        <div class="input-group">
            <label>Password</label>
            <input type="password" name="password" id="password"
            placeholder="Enter your password" required>

            <div class="error" id="passwordError"></div>
        </div>

        <input type="submit" name="login" id="login"
        value="Login as User">

        <a href="user_forgetpassword.py" class="forgot"
        id="forgotLink">
            Forgot Password?
        </a>

        <div class="footer">
            <p>
                Don't have an account?
                <a href="user_reg.py" id="registerLink">Register</a>
            </p>
        </div>

    </form>

</div>

<script>

function switchRole(role) {

    document.getElementById("role").value = role;

    let userBtn = document.getElementById("userBtn");
    let sellerBtn = document.getElementById("sellerBtn");
    let adminBtn = document.getElementById("adminBtn");

    let title = document.getElementById("loginTitle");
    let loginBtn = document.getElementById("login");

    let forgotLink = document.getElementById("forgotLink");
    let registerLink = document.getElementById("registerLink");

    userBtn.classList.remove("active");
    sellerBtn.classList.remove("active");
    adminBtn.classList.remove("active");

    if (role === "user") {

        userBtn.classList.add("active");

        title.innerHTML = "User Login";
        loginBtn.value = "Login as User";

        forgotLink.href = "user_forgetpassword.py";
        registerLink.href = "user_reg.py";

    }

    else if (role === "seller") {

        sellerBtn.classList.add("active");

        title.innerHTML = "Seller Login";
        loginBtn.value = "Login as Seller";

        forgotLink.href = "forgetpassword.py";
        registerLink.href = "seller_reg.py";

    }

    else if (role === "admin") {

        adminBtn.classList.add("active");

        title.innerHTML = "Admin Login";
        loginBtn.value = "Login as Admin";

        forgotLink.style.display = "none";
        registerLink.style.display = "none";

    }

}
</script>

</body>
</html>
""")
if login is not None:

    if role == "user":

        q = """
        SELECT user_id
        FROM userlogin
        WHERE email = %s AND password_hash = %s
        """

        cur.execute(q, (email, password))
        b = cur.fetchone()

        if b:
            print(f"""
            <script>
            alert('User Login Successful');
            document.cookie = "moviex_user_id={b[0]}; Path=/";
            window.location.href = 'profile.py';
            </script>
            """)
        else:
            print("""
            <script>
            alert('Invalid User Email or Password');
            window.location.href = 'login.py';
            </script>
            """)

    elif role == "seller":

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
            alert('Seller Login Successful');
            window.location.href = 'dashboard.py?idd={b[0]}';
            </script>
            """)
        else:
            print("""
            <script>
            alert('Invalid Seller Email or Password');
            window.location.href = 'login.py';
            </script>
            """)

    elif role == "admin":

        print("""
        <script>
        alert('Admin Login Successful');
        window.location.href = 'admin_dashboard.py';
        </script>
        """)

    else:

        print("""
        <script>
        alert('Please select a valid role');
        window.location.href = 'login.py';
        </script>
        """)

    print("""
       <script>
       alert('Admin Login Successful');
       window.location.href = 'admin_dashboard.py';
       </script>
       """)
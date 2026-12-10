#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql, smtplib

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
<title>user Forgot Password</title>

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    </head>

<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial,sans-serif;
}

body{
    background:#f4f6f9;
    display:flex;
    justify-content:center;
    align-items:center;
    min-height:100vh;
}

.container{
    width:400px;
    background:#fff;
    padding:30px;
    border-radius:10px;
    box-shadow:0 4px 15px rgba(0,0,0,0.1);
}

h2{
    text-align:center;
    color:#2c3e50;
    margin-bottom:10px;
}

p{
    text-align:center;
    color:#666;
    font-size:14px;
    margin-bottom:20px;
}

label{
    display:block;
    margin-bottom:5px;
    font-weight:bold;
}

input{
    width:100%;
    padding:12px;
    border:1px solid #ccc;
    border-radius:5px;
    margin-bottom:15px;
}

input:focus{
    outline:none;
    border-color:#007bff;
}

button{
    width:100%;
    padding:12px;
    background:#007bff;
    color:#fff;
    border:none;
    border-radius:5px;
    cursor:pointer;
    font-size:16px;
    backkground_color: blue;
}

button:hover{
    background:#0056b3;
}

.back-link{
    text-align:center;
    margin-top:15px;
}

.back-link a{
    text-decoration:none;
    color:#007bff;
}
</style>
</head>
<body>

<div class="container">
    <h2>User Forgot Password</h2>

    <p>
        Enter your  registered email  receive an password.
    </p>

    <form method="post">


        <label>Email </label>
        <input
            type="email"
            name="email"
            id="email"
            placeholder="Enter Registered Email"
            required>



         <input
    type="submit"
    id="send mail"
    name="sendmail"
    value="send mail" >
    </form>


    <div class="back-link">
        <a href="login.py"> Back to User Login</a>
    </div>
</div>

</body>
</html>

      """)

email = form.getvalue('email')
submit = form.getvalue('sendmail')

if submit is not None:

    sql = "SELECT user_id, username, email, password_hash FROM userlogin WHERE email=%s"
    cur.execute(sql, (email,))

    res = cur.fetchone()

    if res:

        user_id = res[0]
        username = res[1]
        user_email = res[2]
        password = res[3]

        fromadd = "hariniharini5456@gmail.com"
        pwd = "vrbs orvi fmak whum"
        toadd = user_email

        subject = "MovieX - User Forgot Password"

        body = f"""Dear {username},

Your username is: {username}
Your password is: {password}

Your username and password have been sent successfully.
Please check your email.

Thank you,
MovieX Theatre"""

        msg = f"Subject: {subject}\n\n{body}"

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.login(fromadd, pwd)
        server.sendmail(fromadd, toadd, msg)
        server.quit()

        print("""
        <script>
        alert("Password sent successfully. Please check your email.");
        window.location="login.py";
        </script>
        """)

    else:

        print("""
        <script>
        alert("Email not registered!");
        </script>
        """)
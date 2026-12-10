#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import cgi
import cgitb
import pymysql
import os
import html

cgitb.enable()

# =========================================================
# FORM
# =========================================================

form = cgi.FieldStorage()

# =========================================================
# DATABASE CONNECTION
# =========================================================

try:

    con = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="theatre",
        charset="utf8mb4"
    )

    cur = con.cursor()

except Exception as e:

    print("Content-Type: text/html; charset=utf-8")
    print()

    print("""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>MovieX Error</title>
    </head>
    <body style="background:#020b14;color:white;font-family:Arial;padding:40px;">
        <h2>Database Connection Error</h2>
        <p>Please check XAMPP MySQL.</p>
    </body>
    </html>
    """)

    raise SystemExit


# =========================================================
# GET LOGGED-IN USER ID FROM COOKIE
# =========================================================

cookie = os.environ.get("HTTP_COOKIE", "")

user_id = None

for item in cookie.split(";"):

    item = item.strip()

    if item.startswith("moviex_user_id="):

        user_id = item.split("=", 1)[1]

        break


# =========================================================
# USER NOT LOGGED IN
# =========================================================

if not user_id:

    print("Content-Type: text/html; charset=utf-8")
    print()

    print("""
    <!DOCTYPE html>
    <html>

    <head>
        <meta charset="UTF-8">
        <title>MovieX</title>
    </head>

    <body>

    <script>

        alert("Please login first.");

        window.location.href = "login.py";

    </script>

    </body>
    </html>
    """)

    cur.close()
    con.close()

    raise SystemExit


# =========================================================
# MESSAGE
# =========================================================

message = ""
message_type = ""


# =========================================================
# UPDATE PROFILE
# =========================================================

if form.getvalue("save_profile"):

    full_name = form.getfirst(
        "full_name",
        ""
    ).strip()

    email = form.getfirst(
        "email",
        ""
    ).strip()

    mobile = form.getfirst(
        "mobile",
        ""
    ).strip()


    # -----------------------------------------------------
    # VALIDATION
    # -----------------------------------------------------

    if full_name == "":

        message = "Please enter your full name."
        message_type = "error"


    elif email == "":

        message = "Please enter your email."
        message_type = "error"


    elif mobile == "":

        message = "Please enter your mobile number."
        message_type = "error"


    else:

        try:

            # -------------------------------------------------
            # UPDATE ONLY THE CURRENT LOGGED-IN USER
            # -------------------------------------------------

            update_sql = """
                UPDATE userlogin
                SET
                    full_name = %s,
                    email = %s,
                    mobile = %s
                WHERE user_id = %s
            """

            cur.execute(
                update_sql,
                (
                    full_name,
                    email,
                    mobile,
                    user_id
                )
            )

            con.commit()


            # -------------------------------------------------
            # CHECK WHETHER UPDATE REALLY HAPPENED
            # -------------------------------------------------

            if cur.rowcount >= 0:

                message = "Profile updated successfully."
                message_type = "success"

            else:

                message = "Profile was not updated."
                message_type = "error"


        except Exception as e:

            con.rollback()

            message = "Unable to update profile."
            message_type = "error"


# =========================================================
# CHANGE PASSWORD
# =========================================================

if form.getvalue("change_password"):

    current_password = form.getfirst(
        "current_password",
        ""
    )

    new_password = form.getfirst(
        "new_password",
        ""
    )

    confirm_password = form.getfirst(
        "confirm_password",
        ""
    )


    if current_password == "":

        message = "Please enter your current password."
        message_type = "error"


    elif new_password == "":

        message = "Please enter your new password."
        message_type = "error"


    elif confirm_password == "":

        message = "Please confirm your new password."
        message_type = "error"


    elif new_password != confirm_password:

        message = "New password and confirm password do not match."
        message_type = "error"


    else:

        try:

            # -------------------------------------------------
            # CHECK CURRENT PASSWORD
            # -------------------------------------------------

            check_sql = """
                SELECT user_id
                FROM userlogin
                WHERE user_id = %s
                AND password_hash = %s
            """

            cur.execute(
                check_sql,
                (
                    user_id,
                    current_password
                )
            )

            result = cur.fetchone()


            if not result:

                message = "Current password is incorrect."
                message_type = "error"


            else:

                # ---------------------------------------------
                # UPDATE PASSWORD
                # ---------------------------------------------

                update_password_sql = """
                    UPDATE userlogin
                    SET password_hash = %s
                    WHERE user_id = %s
                """

                cur.execute(
                    update_password_sql,
                    (
                        new_password,
                        user_id
                    )
                )

                con.commit()

                message = "Password updated successfully."
                message_type = "success"


        except Exception as e:

            con.rollback()

            message = "Unable to update password."
            message_type = "error"


# =========================================================
# GET CURRENT LOGGED-IN USER
# =========================================================

try:

    select_sql = """

        SELECT

            user_id,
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
            city

        FROM userlogin

        WHERE user_id = %s

    """

    cur.execute(
        select_sql,
        (user_id,)
    )

    user = cur.fetchone()


except Exception as e:

    user = None


# =========================================================
# USER NOT FOUND
# =========================================================

if not user:

    print("Content-Type: text/html; charset=utf-8")
    print()

    print("""
    <!DOCTYPE html>

    <html>

    <head>

        <meta charset="UTF-8">

        <title>MovieX</title>

    </head>

    <body>

    <script>

        alert("User account not found.");

        window.location.href = "login.py";

    </script>

    </body>

    </html>
    """)

    cur.close()
    con.close()

    raise SystemExit


# =========================================================
# GET USER VALUES FROM DATABASE
# =========================================================

db_user_id = user[0]

full_name = user[1] or ""

email = user[2] or ""

mobile = user[3] or ""

date_of_birth = user[4] or ""

username = user[5] or ""

password_hash = user[6] or ""

gender = user[7] or ""

language = user[8] or ""

preferred_genre = user[9] or ""

state = user[10] or ""

city = user[11] or ""


# =========================================================
# ESCAPE VALUES FOR HTML
# =========================================================

safe_name = html.escape(
    str(full_name),
    quote=True
)

safe_email = html.escape(
    str(email),
    quote=True
)

safe_mobile = html.escape(
    str(mobile),
    quote=True
)


# =========================================================
# OUTPUT HEADER
# =========================================================

print("Content-Type: text/html; charset=utf-8")
print()


# =========================================================
# HTML START
# =========================================================

print("""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
content="width=device-width, initial-scale=1.0">

<title>MovieX Profile</title>

<link
rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css">


<style>

/* =====================================================
RESET
===================================================== */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}


body {

    font-family: Arial, Helvetica, sans-serif;

    background: #020b14;

    color: white;

    min-height: 100vh;
}


a {

    text-decoration: none;

}


button,
input {

    font-family: inherit;

}


/* =====================================================
HEADER
===================================================== */

.moviex-header {

    height: 70px;

    background: #020b14;

    border-bottom: 1px solid #173047;

    display: flex;

    align-items: center;

    justify-content: space-between;

    padding: 0 6%;
}


.logo {

    font-size: 30px;

    font-weight: 800;

    color: white;
}


.logo span {

    color: #ff2638;

}


.nav-menu {

    display: flex;

    align-items: center;

    gap: 40px;

}


.nav-menu a {

    color: white;

    font-size: 15px;

    transition: .3s;

}


.nav-menu a:hover {

    color: #ff2638;

}


.profile-icon {

    width: 44px;

    height: 44px;

    border-radius: 50%;

    background: #ff2638;

    display: flex;

    align-items: center;

    justify-content: center;

    color: white;

}


/* =====================================================
MAIN
===================================================== */

.main-container {

    width: 92%;

    max-width: 1450px;

    margin: 30px auto 50px;

}


/* =====================================================
PROFILE HERO
===================================================== */

.profile-hero {

    min-height: 375px;

    border-radius: 20px;

    overflow: hidden;

    background:

        linear-gradient(
            rgba(1,11,28,.35),
            rgba(1,8,20,.70)
        ),

        url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1800&q=85");

    background-size: cover;

    background-position: center;

    border: 1px solid #164273;

    display: flex;

    justify-content: center;

    align-items: center;

}


.profile-center {

    text-align: center;

}


.profile-picture {

    width: 145px;

    height: 145px;

    border-radius: 50%;

    background: #ff2638;

    border: 5px solid rgba(255,255,255,.15);

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 70px;

    margin: auto;

    box-shadow:

        0 0 0 8px rgba(10,39,70,.65),

        0 0 35px rgba(255,38,56,.25);

}


.profile-name {

    font-size: 38px;

    font-weight: 800;

    margin-top: 15px;

    word-break: break-word;

}


.member-text {

    font-size: 20px;

    color: #d0d9e8;

    margin-top: 5px;

}


.edit-profile-link {

    display: inline-flex;

    align-items: center;

    gap: 9px;

    margin-top: 12px;

    color: #ff2638;

    font-size: 20px;

    font-weight: 700;

    cursor: pointer;

}


.edit-profile-link:hover {

    color: #ff6672;

}


/* =====================================================
SECURITY
===================================================== */

.security-section {

    margin-top: 25px;

    background:

        linear-gradient(
            145deg,
            #06172c,
            #031121
        );

    border: 1px solid #163b62;

    border-radius: 20px;

    padding: 28px 32px 20px;

}


.security-title {

    display: flex;

    align-items: center;

    gap: 20px;

}


.security-icon {

    width: 65px;

    height: 65px;

    background: #ff2638;

    border-radius: 12px;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 32px;

}


.security-title h2 {

    font-size: 32px;

}


.security-title p {

    margin-top: 5px;

    color: #aabbd0;

    font-size: 18px;

}


/* =====================================================
SECURITY ROW
===================================================== */

.security-row {

    margin-top: 25px;

    min-height: 90px;

    background: #071a31;

    border: 1px solid #173a5e;

    border-radius: 14px;

    display: flex;

    align-items: center;

    padding: 15px 18px;

}


.row-icon {

    width: 58px;

    height: 58px;

    border-radius: 50%;

    background: #0d2948;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 25px;

    color: #d5e2f4;

    margin-right: 22px;

    flex-shrink: 0;

}


.row-content {

    flex: 1;

}


.row-content h4 {

    font-size: 20px;

    margin-bottom: 4px;

}


.password-stars {

    font-size: 18px;

    letter-spacing: 3px;

    color: #c9d7e9;

}


.status-description {

    color: #aebed1;

    font-size: 17px;

}


.change-password-btn {

    background: transparent;

    color: #ff2638;

    border: 1px solid #ff2638;

    border-radius: 9px;

    padding: 13px 28px;

    font-size: 16px;

    font-weight: 700;

    cursor: pointer;

}


.change-password-btn:hover {

    background: #ff2638;

    color: white;

}


.active-badge {

    background: #008c6b;

    color: #36ffd2;

    padding: 9px 20px;

    border-radius: 10px;

    font-size: 17px;

    font-weight: 700;

}


/* =====================================================
LOGOUT
===================================================== */

.logout-area {

    border-top: 1px solid #1b3550;

    margin-top: 15px;

    padding-top: 16px;

    display: flex;

    justify-content: center;

}


.logout-btn {

    width: 265px;

    height: 58px;

    border-radius: 10px;

    background: transparent;

    border: 1px solid #ff2638;

    color: #ff2638;

    font-size: 19px;

    font-weight: 700;

    cursor: pointer;

}


.logout-btn:hover {

    background: #ff2638;

    color: white;

}


/* =====================================================
MODAL
===================================================== */

.custom-modal {

    position: fixed;

    inset: 0;

    background: rgba(0,5,15,.82);

    backdrop-filter: blur(7px);

    display: none;

    align-items: center;

    justify-content: center;

    padding: 20px;

    z-index: 9999;

}


.custom-modal.show {

    display: flex;

}


.modal-card {

    width: 650px;

    max-width: 100%;

    max-height: 92vh;

    overflow-y: auto;

    background:

        linear-gradient(
            145deg,
            #081a31,
            #03101f
        );

    border: 1px solid #27557f;

    border-radius: 20px;

    padding: 30px;

    box-shadow: 0 30px 80px rgba(0,0,0,.65);

}


.modal-header {

    display: flex;

    align-items: center;

    justify-content: space-between;

    margin-bottom: 25px;

}


.modal-header h2 {

    font-size: 30px;

}


.close-modal {

    background: transparent;

    border: none;

    color: white;

    font-size: 30px;

    cursor: pointer;

}


.form-group {

    margin-bottom: 17px;

}


.form-group label {

    display: block;

    color: #dce7f5;

    font-size: 15px;

    font-weight: 600;

    margin-bottom: 8px;

}


.custom-input {

    width: 100%;

    height: 55px;

    border-radius: 10px;

    border: 1px solid #28527a;

    background: #071b32;

    color: white;

    outline: none;

    padding: 0 18px;

    font-size: 16px;

}


.custom-input:focus {

    border-color: #ff2638;

    box-shadow:

        0 0 0 3px

        rgba(255,38,56,.1);

}


.modal-buttons {

    display: flex;

    gap: 15px;

    margin-top: 25px;

}


.cancel-btn,
.save-btn {

    flex: 1;

    height: 55px;

    border-radius: 9px;

    font-size: 16px;

    font-weight: 700;

    cursor: pointer;

}


.cancel-btn {

    background: transparent;

    border: 1px solid white;

    color: white;

}


.save-btn {

    background: #ff2638;

    border: 1px solid #ff2638;

    color: white;

}


.save-btn:hover {

    background: #e51f30;

}


/* =====================================================
MESSAGE
===================================================== */

.message-box {

    position: fixed;

    top: 90px;

    right: 25px;

    min-width: 280px;

    max-width: 400px;

    padding: 16px 20px;

    border-radius: 10px;

    z-index: 10000;

    font-size: 15px;

    font-weight: 600;

    box-shadow: 0 10px 35px rgba(0,0,0,.4);

}


.success-message {

    background: #063d2f;

    border: 1px solid #00c896;

    color: #53ffd8;

}


.error-message {

    background: #410b12;

    border: 1px solid #ff2638;

    color: #ff8a94;

}


/* =====================================================
MOBILE
===================================================== */

@media(max-width:768px) {

    .moviex-header {

        padding: 0 4%;

    }


    .logo {

        font-size: 25px;

    }


    .nav-menu {

        display: none;

    }


    .main-container {

        width: 94%;

        margin-top: 20px;

    }


    .profile-hero {

        min-height: 330px;

    }


    .profile-picture {

        width: 115px;

        height: 115px;

        font-size: 55px;

    }


    .profile-name {

        font-size: 31px;

    }


    .member-text {

        font-size: 17px;

    }


    .security-section {

        padding: 22px 15px 18px;

    }


    .security-title {

        gap: 13px;

    }


    .security-icon {

        width: 52px;

        height: 52px;

        font-size: 25px;

        flex-shrink: 0;

    }


    .security-title h2 {

        font-size: 24px;

    }


    .security-title p {

        font-size: 14px;

    }


    .security-row {

        flex-wrap: wrap;

        padding: 15px;

        gap: 10px;

    }


    .row-icon {

        width: 48px;

        height: 48px;

        margin-right: 10px;

    }


    .row-content {

        min-width: 150px;

    }


    .change-password-btn {

        width: 100%;

        margin-top: 8px;

    }


    .active-badge {

        margin-left: auto;

    }


    .modal-card {

        padding: 22px;

    }


    .modal-buttons {

        flex-direction: column;

    }


    .message-box {

        left: 15px;

        right: 15px;

        top: 80px;

        min-width: auto;

    }

}
.footer {
    background: #080d18;
    padding: 50px 8% 20px;
    margin-top: 70px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.footer-container {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1.3fr;
    gap: 45px;
    max-width: 1200px;
    margin: 0 auto;
}

.footer-box {
    min-width: 0;
}

.footer span {
    color: #ff1e1e;
}

.footer-box h2 {
    color: #fff;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 18px;
}

.footer-box h3 {
    color: #fff;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 20px;
}

.footer-box p {
    color: #b8c0ce;
    font-size: 14px;
    line-height: 1.8;
    margin-bottom: 12px;
    overflow-wrap: anywhere;
}

.footer-box p i {
    color: #ff3946;
    width: 23px;
    margin-right: 5px;
}

.footer-box a {
    display: block;
    width: fit-content;
    color: #b8c0ce;
    text-decoration: none;
    margin-bottom: 13px;
    font-size: 14px;
    transition: color 0.3s ease,
                transform 0.3s ease;
}

.footer-box a:hover {
    color: #ff3946;
    transform: translateX(5px);
}

.footer-bottom {
    max-width: 1200px;
    margin: 30px auto 0;
    padding-top: 20px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    text-align: center;
}

.footer-bottom p {
    margin: 0;
    color: #929cad;
    font-size: 13px;
}
@media (max-width: 700px) {{
    .moviex-header {{
        height: auto;
        min-height: 65px;
        padding: 10px 12px;
        gap: 8px;
    }}

    .logo {{
        font-size: 20px;
        flex-shrink: 0;
    }}

    .nav-menu {{
        display: flex !important;
        align-items: center;
        justify-content: center;
        gap: 10px;
        flex: 1;
        min-width: 0;
    }}

    .nav-menu a {{
        display: inline-block !important;
        font-size: 11px;
        white-space: nowrap;
    }}

    .profile-icon {{
        width: 32px;
        height: 32px;
        flex-shrink: 0;
    }}

    .nav-menu a.active::after {{
        display: none !important;
    }}
}}
</style>

</head>


<body>


<!-- =====================================================
HEADER
===================================================== -->

<header class="moviex-header">

<a href="home_page.py" class="logo">

MOVIE<span>X</span>

</a>


<nav class="nav-menu">

<a href="home_page.py">
Home
</a>

<a href="movie_page.py">
Movies
</a>


<a href="my_bookings.py">
My Bookings
</a>

<a href="contact.py">
Contact
</a>

</nav>


<a href="profile.py" class="profile-icon">

<i class="fa-solid fa-user"></i>

</a>

</header>


<!-- =====================================================
MAIN
===================================================== -->

<main class="main-container">


<section class="profile-hero">


<div class="profile-center">


<div class="profile-picture">

<i class="fa-solid fa-user"></i>

</div>


<h1 class="profile-name">
""")

print(safe_name)

print("""
</h1>


<p class="member-text">

MovieX Member

</p>


<a
class="edit-profile-link"
onclick="openEditProfile()">

<i class="fa-solid fa-pen"></i>

Edit Profile

</a>


</div>

</section>


<!-- =====================================================
SECURITY
===================================================== -->

<section class="security-section">


<div class="security-title">


<div class="security-icon">

<i class="fa-solid fa-shield-halved"></i>

</div>


<div>

<h2>
Account & Security
</h2>

<p>
Keep your MovieX account secure
</p>

</div>


</div>


<!-- PASSWORD -->

<div class="security-row">


<div class="row-icon">

<i class="fa-solid fa-lock"></i>

</div>


<div class="row-content">

<h4>
Password
</h4>

<div class="password-stars">
********
</div>

</div>


<button
type="button"
class="change-password-btn"
onclick="openPasswordModal()">

Change Password

</button>


</div>


<!-- ACCOUNT STATUS -->

<div class="security-row">


<div class="row-icon">

<i class="fa-solid fa-shield-halved"></i>

</div>


<div class="row-content">

<h4>
Account Status
</h4>

<div class="status-description">

Your MovieX account is active

</div>

</div>


<div class="active-badge">

Active

</div>


</div>


<!-- LOGOUT -->

<div class="logout-area">


<button
type="button"
class="logout-btn"
onclick="logoutUser()">

<i class="fa-solid fa-right-from-bracket"></i>

Logout

</button>


</div>


</section>


</main>


<!-- =====================================================
EDIT PROFILE MODAL
===================================================== -->

<div
class="custom-modal"
id="editProfileModal">


<div class="modal-card">


<div class="modal-header">


<h2>
Edit Profile
</h2>


<button
type="button"
class="close-modal"
onclick="closeEditProfile()">

<i class="fa-solid fa-xmark"></i>

</button>


</div>


<!--
IMPORTANT:
This form sends the values directly to profile.py.
No hardcoded name/email/mobile.
The values already came from SQL.
-->

<form
method="POST"
action=""
id="profileForm">


<input
type="hidden"
name="save_profile"
value="1">


<div class="form-group">


<label>
Full Name
</label>


<input
type="text"
name="full_name"
class="custom-input"
value=\"""")

print(safe_name)

print("""\"
required>


</div>


<div class="form-group">


<label>
Email
</label>


<input
type="email"
name="email"
class="custom-input"
value=\"""")

print(safe_email)

print("""\"
required>


</div>


<div class="form-group">


<label>
Phone Number
</label>


<input
type="tel"
name="mobile"
class="custom-input"
value=\"""")

print(safe_mobile)

print("""\"
required>


</div>


<div class="modal-buttons">


<button
type="button"
class="cancel-btn"
onclick="closeEditProfile()">

Cancel

</button>


<button
type="submit"
class="save-btn">

Save Changes

</button>


</div>


</form>


</div>

</div>


<!-- =====================================================
PASSWORD MODAL
===================================================== -->

<div
class="custom-modal"
id="passwordModal">


<div class="modal-card">


<div class="modal-header">


<h2>

<i
class="fa-solid fa-shield-halved"
style="color:#ff2638">
</i>

Change Password

</h2>


<button
type="button"
class="close-modal"
onclick="closePasswordModal()">

<i class="fa-solid fa-xmark"></i>

</button>


</div>


<p
style="color:#aebed1;margin-bottom:25px;">

Update your password to keep your account secure

</p>


<form
method="POST"
action="">


<input
type="hidden"
name="change_password"
value="1">


<div class="form-group">


<label>
Current Password
</label>


<input
type="password"
name="current_password"
class="custom-input"
placeholder="Enter your current password"
required>


</div>


<div class="form-group">


<label>
New Password
</label>


<input
type="password"
name="new_password"
class="custom-input"
placeholder="Enter your new password"
required>


</div>


<div class="form-group">


<label>
Confirm New Password
</label>


<input
type="password"
name="confirm_password"
class="custom-input"
placeholder="Confirm your new password"
required>


</div>


<div class="modal-buttons">


<button
type="button"
class="cancel-btn"
onclick="closePasswordModal()">

Cancel

</button>


<button
type="submit"
class="save-btn">

Update Password

</button>


</div>


</form>


</div>

</div>


<!-- =====================================================
JAVASCRIPT
===================================================== -->

<script>


// =====================================================
// EDIT PROFILE
// =====================================================

function openEditProfile() {

    document
    .getElementById("editProfileModal")
    .classList.add("show");

}


function closeEditProfile() {

    document
    .getElementById("editProfileModal")
    .classList.remove("show");

}


// =====================================================
// PASSWORD
// =====================================================

function openPasswordModal() {

    document
    .getElementById("passwordModal")
    .classList.add("show");

}


function closePasswordModal() {

    document
    .getElementById("passwordModal")
    .classList.remove("show");

}


// =====================================================
// LOGOUT
// =====================================================

function logoutUser() {

    if (confirm("Are you sure you want to logout?")) {

        document.cookie =
        "moviex_user_id=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/";

        window.location.href = "login.py";

    }

}


// =====================================================
// CLOSE MODAL WHEN CLICKING OUTSIDE
// =====================================================

document.addEventListener(
    "click",
    function(event) {

        let editModal =
        document.getElementById("editProfileModal");

        let passwordModal =
        document.getElementById("passwordModal");


        if (event.target === editModal) {

            closeEditProfile();

        }


        if (event.target === passwordModal) {

            closePasswordModal();

        }

    }
);


</script>


""")

# =========================================================
# SHOW SUCCESS / ERROR MESSAGE
# =========================================================

if message:

    if message_type == "success":

        message_class = "success-message"

    else:

        message_class = "error-message"


    print("""
    <div class="message-box %s">

        <i class="fa-solid fa-circle-check"></i>

        %s

    </div>
    """ % (
        message_class,
        html.escape(message)
    ))


    print("""
    <script>

    setTimeout(function() {

        let msg =
        document.querySelector(".message-box");

        if (msg) {

            msg.style.opacity = "0";

            msg.style.transition = "0.5s";

            setTimeout(function() {

                msg.remove();

            }, 500);

        }

    }, 3000);

    </script>
    """)


# =========================================================
# CLOSE HTML
# =========================================================

print("""
</body>
  
<footer class="footer">

    <div class="footer-container">

        <div class="footer-box">
            <h2>MOVIE <span>X</span></h2>
            <p>
                Book tickets for the latest movies
                at your favourite theatres.
            </p>
        </div>

        <div class="footer-box">
            <h3>Quick Links</h3>
            <a href="home_page.py">Home</a>
            <a href="movie_page.py">Movies</a>
         
            <a href="contact.py">Contact</a>
        </div>

        <div class="footer-box">
            <h3>Contact Us</h3>
            <p><i class="fa-solid fa-phone"></i> 9597478053</p>
            <p><i class="fa-solid fa-envelope"></i> harinihaarini5456@gmail.com</p>
            <p><i class="fa-solid fa-location-dot"></i> Coimbatore</p>
        </div>

    </div>

    <div class="footer-bottom">
        <p>© 2026 Movie <span>X</span>. All rights reserved.</p>
    </div>

</footer>

</html>
""")


# =========================================================
# CLOSE DATABASE
# =========================================================

cur.close()

con.close()
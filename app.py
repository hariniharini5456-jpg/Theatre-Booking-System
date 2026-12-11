from flask import Flask, request, redirect, session, render_template_string
import pymysql
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "moviex-secret-key")


# DATABASE CONNECTION
def get_db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "theatre_recovered"),
        charset="utf8mb4",
        ssl={"check_hostname": False} if os.environ.get("DB_HOST") else None
    )


# LOGIN PAGE
@app.route("/")
def home():
    return """
    <h2>MovieX Login</h2>
    <form method="POST" action="/login">
        <input type="email" name="email" placeholder="Email" required><br><br>
        <input type="password" name="password" placeholder="Password" required><br><br>
        <select name="role">
            <option value="user">User</option>
            <option value="seller">Seller</option>
        </select><br><br>
        <button type="submit">Login</button>
    </form>
    """


# LOGIN PROCESS
@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    role = request.form.get("role", "user")

    con = get_db()
    cur = con.cursor()

    try:
        if role == "user":
            cur.execute(
                "SELECT user_id FROM userlogin WHERE email=%s AND password=%s",
                (email, password)
            )
            result = cur.fetchone()

            if result:
                session["user_id"] = result[0]
                return redirect("/profile")

        elif role == "seller":
            cur.execute(
                "SELECT seller_id FROM seller WHERE email=%s AND password=%s",
                (email, password)
            )
            result = cur.fetchone()

            if result:
                session["seller_id"] = result[0]
                return redirect("/seller-dashboard")

        return "Invalid Login! <a href='/'>Try Again</a>"

    finally:
        cur.close()
        con.close()


# USER PROFILE PAGE
PROFILE_HTML = """
<!DOCTYPE html>
<html>
<head>
<title>MovieX User Profile</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: #020b14;
    color: white;
    font-family: Arial;
}

header {
    padding: 22px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #173047;
}

.logo {
    font-size: 28px;
    font-weight: bold;
    color: white;
    text-decoration: none;
}

.logo span {
    color: #ff2638;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 15px;
}

nav a:hover {
    color: #ff2638;
}

main {
    width: 90%;
    max-width: 1200px;
    margin: 35px auto;
}

.hero {
    height: 350px;
    border-radius: 20px;
    background:
    linear-gradient(#020b1499, #020b14dd),
    url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1500&q=80");
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    border: 1px solid #164273;
}

.avatar {
    background: #ff2638;
    width: 125px;
    height: 125px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 55px;
    margin: auto;
}

h1 {
    margin-top: 20px;
    font-size: 35px;
}

.member {
    color: #bdc9d9;
    margin-top: 10px;
}

.edit {
    display: inline-block;
    margin-top: 18px;
    color: #ff2638;
    font-weight: bold;
    cursor: pointer;
}

.security {
    background: #06172c;
    border: 1px solid #163b62;
    border-radius: 20px;
    margin-top: 25px;
    padding: 30px;
}

.security h2 {
    font-size: 28px;
    margin-bottom: 20px;
}

.row {
    background: #071a31;
    border: 1px solid #173a5e;
    padding: 22px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 18px;
    gap: 15px;
}

.row p {
    color: #bdc9d9;
    margin-top: 8px;
}

button {
    padding: 13px 22px;
    border-radius: 8px;
    border: 1px solid #ff2638;
    background: transparent;
    color: #ff2638;
    font-weight: bold;
    cursor: pointer;
}

button:hover {
    background: #ff2638;
    color: white;
}

.active {
    color: #36ffd2;
    background: #008c6b;
    padding: 10px 18px;
    border-radius: 8px;
}

.logout {
    width: 100%;
    margin-top: 25px;
}

.modal {
    display: none;
    position: fixed;
    inset: 0;
    background: #000d;
    justify-content: center;
    align-items: center;
    padding: 20px;
}

.modal.show {
    display: flex;
}

.card {
    background: #081a31;
    border: 1px solid #27557f;
    padding: 30px;
    border-radius: 15px;
    width: 500px;
    max-width: 100%;
    max-height: 90vh;
    overflow-y: auto;
}

.card h2 {
    margin-bottom: 20px;
}

input {
    width: 100%;
    padding: 15px;
    margin-bottom: 15px;
    background: #071b32;
    border: 1px solid #28527a;
    color: white;
    border-radius: 8px;
}

.message {
    text-align: center;
    margin: 20px;
    color: #36ffd2;
}

footer {
    background: #080d18;
    text-align: center;
    padding: 35px;
    margin-top: 60px;
    color: #bdc9d9;
}

@media(max-width:700px) {
    header {
        flex-direction: column;
        gap: 20px;
    }

    nav a {
        margin: 0 5px;
        font-size: 12px;
    }

    .row {
        flex-wrap: wrap;
    }

    .security {
        padding: 20px;
    }
}
</style>
</head>

<body>

<header>
<a href="/" class="logo">MOVIE<span>X</span></a>

<nav>
<a href="/">Home</a>
<a href="/movies">Movies</a>
<a href="/my-bookings">My Bookings</a>
<a href="/contact">Contact</a>
</nav>
</header>

<main>

<section class="hero">
<div>
<div class="avatar">
<i class="fa-solid fa-user"></i>
</div>

<h1>{{ user.full_name }}</h1>
<p class="member">MovieX Member</p>

<a class="edit" onclick="openModal('editModal')">
<i class="fa-solid fa-pen"></i> Edit Profile
</a>
</div>
</section>

<section class="security">

<h2><i class="fa-solid fa-shield-halved"></i> Account & Security</h2>

<div class="row">
<div>
<h3>Password</h3>
<p>********</p>
</div>

<button onclick="openModal('passwordModal')">
Change Password
</button>
</div>

<div class="row">
<div>
<h3>Account Status</h3>
<p>Your MovieX account is active</p>
</div>

<span class="active">Active</span>
</div>

<button class="logout" onclick="logoutUser()">
<i class="fa-solid fa-right-from-bracket"></i> Logout
</button>

</section>

</main>

<!-- EDIT PROFILE MODAL -->
<div class="modal" id="editModal">
<div class="card">

<h2>Edit Profile</h2>

<form method="POST" action="/profile">

<input type="hidden" name="save_profile" value="1">

<input name="full_name" value="{{ user.full_name }}" placeholder="Full Name" required>

<input type="email" name="email" value="{{ user.email }}" placeholder="Email" required>

<input type="tel" name="mobile" value="{{ user.mobile }}" placeholder="Mobile Number" required>

<button type="submit">Save Changes</button>
<button type="button" onclick="closeModal('editModal')">Cancel</button>

</form>

</div>
</div>

<!-- CHANGE PASSWORD MODAL -->
<div class="modal" id="passwordModal">
<div class="card">

<h2>Change Password</h2>

<form method="POST" action="/profile">

<input type="hidden" name="change_password" value="1">

<input type="password" name="current_password" placeholder="Current Password" required>

<input type="password" name="new_password" placeholder="New Password" required>

<input type="password" name="confirm_password" placeholder="Confirm New Password" required>

<button type="submit">Update Password</button>
<button type="button" onclick="closeModal('passwordModal')">Cancel</button>

</form>

</div>
</div>

{% if message %}
<div class="message">{{ message }}</div>
{% endif %}

<footer>
MOVIE X © 2026 | All Rights Reserved
</footer>

<script>
function openModal(id) {
    document.getElementById(id).classList.add("show");
}

function closeModal(id) {
    document.getElementById(id).classList.remove("show");
}

function logoutUser() {
    if (confirm("Are you sure you want to logout?")) {
        window.location.href = "/logout";
    }
}
</script>

</body>
</html>
"""


# PROFILE ROUTE
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]
    message = ""

    con = get_db()
    cur = con.cursor()

    try:
        if request.method == "POST":

            # EDIT PROFILE
            if request.form.get("save_profile"):

                name = request.form.get("full_name", "").strip()
                email = request.form.get("email", "").strip()
                mobile = request.form.get("mobile", "").strip()

                cur.execute(
                    """
                    UPDATE userlogin
                    SET full_name=%s, email=%s, mobile=%s
                    WHERE user_id=%s
                    """,
                    (name, email, mobile, user_id)
                )

                con.commit()
                message = "Profile updated successfully!"

            # CHANGE PASSWORD
            elif request.form.get("change_password"):

                current = request.form.get("current_password")
                new = request.form.get("new_password")
                confirm = request.form.get("confirm_password")

                if new != confirm:
                    message = "Passwords do not match!"

                else:
                    cur.execute(
                        "SELECT user_id FROM userlogin WHERE user_id=%s AND password_hash=%s",
                        (user_id, current)
                    )

                    if cur.fetchone():

                        cur.execute(
                            "UPDATE userlogin SET password_hash=%s WHERE user_id=%s",
                            (new, user_id)
                        )

                        con.commit()
                        message = "Password changed successfully!"

                    else:
                        message = "Current password is incorrect!"

        cur.execute(
            "SELECT user_id, full_name, email, mobile FROM userlogin WHERE user_id=%s",
            (user_id,)
        )

        row = cur.fetchone()

        if not row:
            session.clear()
            return redirect("/")

        user = {
            "user_id": row[0],
            "full_name": row[1] or "",
            "email": row[2] or "",
            "mobile": row[3] or ""
        }

        return render_template_string(
            PROFILE_HTML,
            user=user,
            message=message
        )

    finally:
        cur.close()
        con.close()

@app.route("/seller-dashboard", methods=["GET", "POST"])
def seller_dashboard():
    if "seller_id" not in session:
        return redirect("/")

    seller_id = session["seller_id"]
    message = ""

    con = get_db()
    cur = con.cursor()

    try:
        if request.method == "POST":

            # EDIT PROFILE
            if request.form.get("save_profile"):
                username = request.form.get("username", "").strip()
                phone = request.form.get("phone", "").strip()

                if username and phone:
                    cur.execute("""
                        UPDATE seller
                        SET username=%s, phone=%s
                        WHERE seller_id=%s
                    """, (username, phone, seller_id))

                    con.commit()
                    message = "Profile updated successfully!"

                else:
                    message = "Please fill all fields."

            # CHANGE PASSWORD
            elif request.form.get("change_password"):
                current = request.form.get("current_password", "")
                new = request.form.get("new_password", "")
                confirm = request.form.get("confirm_password", "")

                cur.execute(
                    "SELECT password FROM seller WHERE seller_id=%s",
                    (seller_id,)
                )
                result = cur.fetchone()

                if not result or current != result[0]:
                    message = "Current password is incorrect."

                elif not new:
                    message = "Please enter a new password."

                elif new != confirm:
                    message = "Passwords do not match."

                else:
                    cur.execute("""
                        UPDATE seller SET password=%s
                        WHERE seller_id=%s
                    """, (new, seller_id))

                    con.commit()
                    message = "Password changed successfully!"

            # PROFILE PHOTO UPLOAD
            elif "image" in request.files:
                photo = request.files["image"]

                if photo and photo.filename:
                    filename = secure_filename(photo.filename)

                    os.makedirs("uploads", exist_ok=True)
                    photo.save(os.path.join("uploads", filename))

                    cur.execute("""
                        UPDATE seller SET shop_logo=%s
                        WHERE seller_id=%s
                    """, (filename, seller_id))

                    con.commit()
                    message = "Profile photo updated!"

        cur.execute("""
            SELECT username, email, phone, shop_logo, status
            FROM seller WHERE seller_id=%s
        """, (seller_id,))

        seller = cur.fetchone()

        if not seller:
            session.clear()
            return redirect("/")

        return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>MovieX Seller Dashboard</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css" rel="stylesheet">

<style>
*{box-sizing:border-box}
body{
    margin:0;
    background:#020b14;
    color:white;
    font-family:Arial;
}
.navbar{
    background:#061629;
    padding:16px 5%;
    border-bottom:1px solid #183958;
}
.brand{
    color:white;
    font-size:27px;
    font-weight:800;
    text-decoration:none;
}
.brand span{color:#ff2638}
.nav-link{
    color:white!important;
    padding:10px 15px!important;
}
.nav-link:hover{color:#ff2638!important}
.dropdown-menu{
    background:#10243b;
    border:1px solid #294664;
}
.dropdown-item{color:white}
.dropdown-item:hover{
    background:#ff2638;
    color:white;
}
.container-main{
    max-width:1100px;
    margin:45px auto;
    padding:20px;
}
.welcome{
    margin-bottom:30px;
}
.welcome h1{
    font-weight:800;
}
.welcome span{color:#ff2638}
.profile-card{
    background:linear-gradient(145deg,#0a1d32,#04101f);
    border:1px solid #193b5c;
    border-radius:20px;
    padding:35px;
    display:flex;
    align-items:center;
    gap:35px;
    flex-wrap:wrap;
}
.avatar{
    width:130px;
    height:130px;
    border-radius:50%;
    object-fit:cover;
    border:4px solid #ff2638;
}
.profile-info h2{
    font-weight:800;
}
.profile-info p{color:#b7c6d9}
.btn-red{
    background:#ff2638;
    color:white;
    border:0;
    padding:11px 20px;
    border-radius:8px;
    font-weight:bold;
}
.btn-red:hover{
    background:#d7192a;
    color:white;
}
.btn-blue{
    background:#173b60;
    color:white;
    border:0;
    padding:11px 20px;
    border-radius:8px;
}
.btn-blue:hover{background:#24527e;color:white}
.section-card{
    background:#07172a;
    border:1px solid #193b5c;
    padding:25px;
    border-radius:16px;
    margin-top:25px;
}
.section-card h3{margin-bottom:18px}
input{
    width:100%;
    padding:12px;
    margin-bottom:15px;
    border-radius:8px;
    border:1px solid #294664;
    background:#0b2038;
    color:white;
}
label{margin-bottom:7px}
.message{
    background:#143b2c;
    color:#8df5bd;
    padding:15px;
    border-radius:10px;
    margin-bottom:20px;
}
@media(max-width:600px){
    .profile-card{padding:25px}
    .container-main{margin:20px auto}
}
</style>
</head>

<body>

<nav class="navbar navbar-expand-lg">
<div class="container-fluid">

<a class="brand" href="/seller-dashboard">MOVIE<span>X</span></a>

<button class="navbar-toggler bg-light" data-bs-toggle="collapse" data-bs-target="#nav">
☰
</button>

<div class="collapse navbar-collapse" id="nav">
<ul class="navbar-nav ms-auto">

<li class="nav-item dropdown">
<a class="nav-link dropdown-toggle" data-bs-toggle="dropdown">
🎬 Movie
</a>
<ul class="dropdown-menu">
<li><a class="dropdown-item" href="/seller-dashboard#movies">Add Movies</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#movies">Edit Movies</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#movies">View Movies</a></li>
</ul>
</li>

<li class="nav-item dropdown">
<a class="nav-link dropdown-toggle" data-bs-toggle="dropdown">
🎭 Theatre
</a>
<ul class="dropdown-menu">
<li><a class="dropdown-item" href="/seller-dashboard#theatres">Add Theatre</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#theatres">Edit Theatre</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#theatres">View Theatre</a></li>
</ul>
</li>

<li class="nav-item dropdown">
<a class="nav-link dropdown-toggle" data-bs-toggle="dropdown">
📅 Shows
</a>
<ul class="dropdown-menu">
<li><a class="dropdown-item" href="/seller-dashboard#shows">Add Shows</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#shows">Edit Shows</a></li>
<li><a class="dropdown-item" href="/seller-dashboard#shows">View Shows</a></li>
</ul>
</li>

<li class="nav-item">
<a class="nav-link" href="/logout"
onclick="return confirm('Are you sure you want to logout?')">
<i class="fa-solid fa-right-from-bracket"></i> Logout
</a>
</li>

</ul>
</div>
</div>
</nav>

<div class="container-main">

<div class="welcome">
<h1>Seller <span>Dashboard</span></h1>
<p>Welcome to MovieX Seller Management</p>
</div>

{% if message %}
<div class="message">{{ message }}</div>
{% endif %}

<div class="profile-card">

<form method="POST" enctype="multipart/form-data">
<label for="photo">
{% if seller[3] %}
<img class="avatar" src="/uploads/{{ seller[3] }}">
{% else %}
<img class="avatar" src="https://placehold.co/130x130/ff2638/ffffff?text=SELLER">
{% endif %}
</label>

<input type="file" name="image" id="photo"
accept="image/*" onchange="this.form.submit()" hidden>
</form>

<div class="profile-info">
<h2>{{ seller[0] }}</h2>
<p><i class="fa-solid fa-envelope"></i> {{ seller[1] }}</p>
<p><i class="fa-solid fa-phone"></i> {{ seller[2] }}</p>
<p><i class="fa-solid fa-store"></i> Seller Status: {{ seller[4] }}</p>
<button class="btn-red" onclick="showModal('edit')">Edit Profile</button>
<button class="btn-blue" onclick="showModal('password')">Change Password</button>
</div>
</div>

<div class="section-card" id="movies">
<h3>🎬 Movie Management</h3>
<p>Add, edit and manage your movies.</p>
</div>

<div class="section-card" id="theatres">
<h3>🎭 Theatre Management</h3>
<p>Add, edit and manage your theatres.</p>
</div>

<div class="section-card" id="shows">
<h3>📅 Show Management</h3>
<p>Schedule and manage movie shows.</p>
</div>

</div>

<div class="modal fade" id="edit">
<div class="modal-dialog modal-dialog-centered">
<div class="modal-content bg-dark text-white p-4">
<h3>Edit Seller Profile</h3>
<form method="POST">
<label>Username</label>
<input name="username" value="{{ seller[0] }}" required>
<label>Phone</label>
<input name="phone" value="{{ seller[2] }}" required>
<button class="btn-red" name="save_profile" value="1">Save Changes</button>
<button type="button" class="btn-blue" data-bs-dismiss="modal">Cancel</button>
</form>
</div>
</div>
</div>

<div class="modal fade" id="password">
<div class="modal-dialog modal-dialog-centered">
<div class="modal-content bg-dark text-white p-4">
<h3>Change Password</h3>
<form method="POST">
<label>Current Password</label>
<input type="password" name="current_password" required>
<label>New Password</label>
<input type="password" name="new_password" required>
<label>Confirm Password</label>
<input type="password" name="confirm_password" required>
<button class="btn-red" name="change_password" value="1">Update Password</button>
<button type="button" class="btn-blue" data-bs-dismiss="modal">Cancel</button>
</form>
</div>
</div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
function showModal(id){
    new bootstrap.Modal(document.getElementById(id)).show();
}
</script>

</body>
</html>
""", seller=seller, message=message)

    finally:
        cur.close()
        con.close()


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    from flask import send_from_directory
    return send_from_directory("uploads", filename)

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# RUN APP
if __name__ == "__main__":
    app.run(debug=True)
#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql, os

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()

form = cgi.FieldStorage()
seller_id = form.getfirst("idd", "")

if not seller_id.isdigit() or int(seller_id) <= 0:
    print("""
    <script>
    alert('Seller ID missing');
    window.location.href='login.py';
    </script>
    """)
    raise SystemExit

print("""

<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Profile Page</title>

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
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
    background: #f3f6fb;
    min-height: 100vh;
    color: #172b4d;
}

/* Premium Dark Blue Navbar */
.navbar {
    background: linear-gradient(135deg, #071426 0%, #0b1f3a 55%, #102d52 100%);
    padding: 15px 28px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 5px 22px rgba(3, 15, 35, 0.20);
}

.navbar-brand {
    color: #ffffff !important;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 1px;
    text-decoration: none;
    transition: color 0.3s ease;
}

.navbar-brand:hover {
    color: #93c5fd !important;
}

.nav-link {
    color: #d6e3f5 !important;
    font-size: 14px;
    font-weight: 600;
    padding: 10px 15px !important;
    margin: 0 3px;
    border-radius: 8px;
    transition: all 0.25s ease;
}

.nav-link:hover,
.nav-link:focus {
    color: #ffffff !important;
    background: rgba(59, 130, 246, 0.18);
}

.navbar-nav .nav-link.active {
    color: #ffffff !important;
    background: #173b68;
}

.navbar-toggler {
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 8px;
    padding: 7px 10px;
}

.navbar-toggler:focus {
    box-shadow: 0 0 0 3px rgba(96, 165, 250, 0.18);
}

.navbar-toggler-icon {
    filter: brightness(0) invert(1);
}

/* Premium Dropdown */
.dropdown-menu {
    background: #ffffff;
    border: 1px solid #e1e8f2;
    border-radius: 12px;
    padding: 8px;
    margin-top: 10px !important;
    min-width: 200px;
    box-shadow: 0 14px 35px rgba(7, 20, 38, 0.18);
}

.dropdown-item {
    color: #243852;
    padding: 10px 13px;
    border-radius: 7px;
    font-size: 14px;
    font-weight: 500;
    transition: all 0.2s ease;
}

.dropdown-item:hover,
.dropdown-item:focus {
    background: #eaf1fc;
    color: #123c70;
}

.dropdown-divider {
    border-color: #e8edf5;
}

/* Profile Section */
.profile-section {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 85vh;
    padding: 35px 20px;
}

.profile-card {
    text-align: center;
    width: 100%;
    max-width: 480px;
    padding: 40px 30px;
    background: #ffffff;
    border: 1px solid #e3eaf4;
    border-radius: 22px;
    box-shadow: 0 18px 50px rgba(10, 35, 70, 0.09);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.profile-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 22px 55px rgba(10, 35, 70, 0.13);
}

.profile-pic {
    width: 140px;
    height: 140px;
    border-radius: 50%;
    object-fit: cover;
    border: 4px solid #123c70;
    padding: 3px;
    background: #ffffff;
    box-shadow: 0 7px 22px rgba(18, 60, 112, 0.15);
}

.welcome {
    color: #102d52;
    font-size: 28px;
    margin: 20px 0 25px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

/* Buttons */
.btn {
    border: none;
    padding: 12px 22px;
    border-radius: 9px;
    color: #ffffff;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.25s ease;
}

.edit-btn {
    background: #123c70;
    box-shadow: 0 5px 13px rgba(18, 60, 112, 0.18);
}

.edit-btn:hover {
    background: #0b2850;
    color: #ffffff;
    transform: translateY(-2px);
}

.pass-btn {
    background: #253e60;
    box-shadow: 0 5px 13px rgba(20, 45, 80, 0.15);
}

.pass-btn:hover {
    background: #142b49;
    color: #ffffff;
    transform: translateY(-2px);
}

/* Modal Overlay */
.modal {
    display: none;
    position: fixed;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    padding: 18px;
    background: rgba(3, 13, 29, 0.68);
    backdrop-filter: blur(5px);
    justify-content: center;
    align-items: center;
    z-index: 9999;
}

/* Modal Content */
.modal-content {
    width: 100%;
    max-width: 400px;
    max-height: 90vh;
    overflow-y: auto;
    background: #ffffff;
    padding: 30px 25px;
    border: 1px solid #e2eaf5;
    border-radius: 16px;
    position: relative;
    box-shadow: 0 25px 70px rgba(0, 0, 0, 0.22);
    animation: modalAppear 0.25s ease;
}

.modal-content h2,
.modal-content h3 {
    color: #102d52;
    font-weight: 700;
    margin-bottom: 20px;
}

@keyframes modalAppear {
    from {
        opacity: 0;
        transform: translateY(12px) scale(0.98);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

.close {
    position: absolute;
    top: 9px;
    right: 16px;
    font-size: 28px;
    color: #64748b;
    cursor: pointer;
    transition: color 0.2s ease;
}

.close:hover {
    color: #102d52;
}

.modal-content label {
    display: block;
    margin-top: 12px;
    color: #263b56;
    font-size: 14px;
    font-weight: 600;
}

.modal-content input {
    width: 100%;
    padding: 11px 12px;
    margin-top: 6px;
    border: 1px solid #d6e0ed;
    border-radius: 8px;
    background: #f8faff;
    color: #172b4d;
    outline: none;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.modal-content input:focus {
    border-color: #123c70;
    background: #ffffff;
    box-shadow: 0 0 0 3px rgba(18, 60, 112, 0.10);
}

.save-profile-btn {
    width: 100%;
    margin-top: 18px;
    padding: 12px;
    border: none;
    border-radius: 8px;
    background: #123c70;
    color: #ffffff;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.25s ease;
}

.save-profile-btn:hover {
    background: #0b2850;
}

/* Mobile Responsive */
@media (max-width: 991px) {
    .navbar {
        padding: 13px 18px;
    }

    .navbar-collapse {
        margin-top: 14px;
        padding: 12px;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-radius: 12px;
    }

    .nav-link {
        padding: 11px 13px !important;
        margin: 3px 0;
    }

    .dropdown-menu {
        margin-top: 5px !important;
        box-shadow: none;
    }
}

@media (max-width: 480px) {
    .profile-section {
        min-height: 80vh;
        padding: 25px 15px;
    }

    .profile-card {
        padding: 32px 18px;
        border-radius: 18px;
    }

    .profile-pic {
        width: 120px;
        height: 120px;
    }

    .welcome {
        font-size: 23px;
        margin: 18px 0 22px;
    }

    .btn {
        padding: 11px 15px;
        font-size: 13px;
    }

    .modal-content {
        padding: 28px 20px;
    }
}

    </style>
  </head>""")
print(f'''

  <body>
   <nav class="navbar navbar-expand-lg navbar-dark bg-info">
    <div class="container">
        <a class="navbar-brand" href="">
            MOVIEX  
        </a>

       

        <div class="collapse navbar-collapse" id="mynavbar">
            <ul class="navbar-nav ms-auto">

                <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle"
                       href="#"
                       data-bs-toggle="dropdown">
                      <i class="fa-solid fa-clapperboard"></i>  Movie
                    </a>

                    <ul class="dropdown-menu">
                        <li>
                            <a class="dropdown-item" href="addmovie_reg.py?idd={seller_id}">
                               <i class="fa-solid fa-circle-plus"></i> Add Movies
                            </a>
                        </li>

                         <li>
                            <a class="dropdown-item" href="addmovie_detail.py?idd={seller_id}">
                           <i class="fa-solid fa-pen-to-square"></i> Edit Movies
                            </a>
                        </li>
                        <li>
                            <a class="dropdown-item" href="viewmovies.py?idd={seller_id}">
                             <i class="fa-solid fa-eye"></i> View Movies

                            </a>
                        </li>
                    </ul>
                    
                    
     <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle"
                       href="#"
                       data-bs-toggle="dropdown">
                      <i class="fa-solid fa-clapperboard"></i>  Theatre
                    </a>

                    <ul class="dropdown-menu">
                        <li>
                            <a class="dropdown-item" href="addtheatre_reg.py?idd={seller_id}">
                               <i class="fa-solid fa-circle-plus"></i> Add Theatre
                            </a>
                        </li>


                           <li>
                            <a class="dropdown-item" href="addtheare_detail.py?idd={seller_id}">
                            <i class="fa-solid fa-pen-to-square"></i> Edit Theatre

                            </a>
                        </li>
                        
                        <li>
                            <a class="dropdown-item" href="viewtheatre.py?idd={seller_id}">
                             <i class="fa-solid fa-eye"></i> View Theatre

                            </a>
                        </li>
                    </ul>
                    
                    
                    
                       <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle"
                       href="#"
                       data-bs-toggle="dropdown">
                      <i class="fa-solid fa-clapperboard"></i>  Shows
                    </a>

                    <ul class="dropdown-menu">
                        <li>
                            <a class="dropdown-item" href="addmovie_show.py?idd={seller_id}">
                               <i class="fa-solid fa-circle-plus"></i> Add Shows
                            </a>
                        </li>
                        
                        
                          <li>
                            <a class="dropdown-item" href="addshow_detail.py?idd={seller_id}">
                            <i class="fa-solid fa-pen-to-square"></i> Edit Show

                            </a>
                        </li>
                        
                        <li>
                            <a class="dropdown-item" href="viewshows.py?idd={seller_id}">
                             <i class="fa-solid fa-eye"></i> View Shows

                            </a>
                        </li>
                    </ul>
                    
                    
                    
                     



                    </ul>
                </li>

                <li class="nav-item">
                    <a class="nav-link" href="login.py">
                        <i class="fa-solid fa-right-from-bracket"></i> Logout
                    </a>
                </li>

            </ul>
        </div>
    </div>
</nav>

''')
q = """
SELECT seller_id, username, email, phone, state, city,
       pincode, shop_logo, status, password, created_at
FROM seller
WHERE seller_id = %s
"""
cur.execute(q, (seller_id,))
data = cur.fetchall()

for i in data:
    seller_id = i[0]
    username = str(i[1] or "")
    Email = str(i[2] or "")
    Phone = str(i[3] or "")
    state = str(i[4] or "")
    city = str(i[5] or "")
    pincode = str(i[6] or "")

    image = "uploads/" + i[7] if i[7] else "img/default-profile.png"
    number = Phone

    print(f"""



        <div class="profile-section">
          <div class="profile-card">
          <form method="post" enctype="multipart/form-data">
          <label for="abc">

            <img src="{image}" class="profile-pic" style="cursor:pointer;">
            </label>
            <input type="file" name="image" id="abc" onchange="this.form.submit()" style="display:none;">
            </form>


            <h1 class="welcome">{username}</h1>

            <button class="btn edit-btn" onclick="openEditModal()">
              Edit Profile
            </button>

            <button class="btn pass-btn" onclick="openPasswordModal()">
              Change Password
            </button>
          </div>
        </div>


    <form method="post" enctype="multipart/form-data">
        <div id="editModal" class="modal">
          <div class="modal-content">
            <span class="close" onclick="closeEditModal()">&times;</span>

            <h2>Edit Profile</h2>



          <div>
    <input type="hidden" name="idd" value="{seller_id}">
</div>
             <div style="text-align: center">
            </div>

             <div style="text-align: center">
            <label>username</label>
            <input type="text" placeholder="Username" name="username" id="username" value="{username}">
             </div>


             <div style="text-align: center">
            <label>number</label>
            <input type="text" placeholder="Phone Number" name="number" id="number" value="{number}">
             </div>

            <div style="text-align: center">
            <input type="submit" class="btn btn-success"          
            id="save_changes"
            name="save_changes"
            value="save_changes">
            </div>

          </div>
        </div>
        </form>

    <form method="post">

<input type="hidden" name="idd" value="{seller_id}">

<div id="passwordModal" class="modal">

    

        <div class="modal-content">

            <span class="close" onclick="closePasswordModal()">&times;</span>

            <h3>Change Password</h3>

            <div class="mb-3">
                <label>Current Password</label>
                <input type="password"
                       class="form-control"
                       id="current_password"
                       name="current_password">
            </div>

            <div class="mb-3">
                <label>New Password</label>
                <input type="password"
                       class="form-control"
                       id="new_password"
                       name="new_password">
            </div>

            <div class="mb-3">
                <label>Confirm Password</label>
                <input type="password"
                       class="form-control"
                       id="confirm_password"
                       name="confirm_password">
            </div>

            <input type="submit"
                   class="btn btn-success w-100"
                   name="change_password"
                   value="Change Password">

        </div>

    </div>

</form>
    """)

print("""
    <script>
      function openEditModal() {
        document.getElementById("editModal").style.display = "flex";
      }

      function closeEditModal() {
        document.getElementById("editModal").style.display = "none";
      }

      function openPasswordModal() {
        document.getElementById("passwordModal").style.display = "flex";
      }

      function closePasswordModal() {
        document.getElementById("passwordModal").style.display = "none";
      }
    </script>


  </body>
</html>
""")

change_password = form.getvalue('change_password')
current_password = form.getvalue('current_password')
new_password = form.getvalue('new_password')
confirm_password = form.getvalue('confirm_password')

if 'image' in form:
    photo = form['image']
    if photo.filename:
        img = os.path.basename(photo.filename)
        os.makedirs("uploads", exist_ok=True)

        with open("uploads/" + img, "wb") as f:
            f.write(photo.file.read())

        if photo.filename:
            a1 = """
            UPDATE seller
            SET shop_logo = %s
            WHERE seller_id = %s
            """
            cur.execute(a1, (img, seller_id))
        con.commit()
    print(
        f'''<script>alert ('image updated successfully '); location.href="movie_dashboard.py?idd={seller_id}"</script> ''')

username = form.getvalue('username')
number = form.getvalue('number')
save_changes = form.getvalue('save_changes')
if save_changes is not None:

    if not seller_id:
        print("""
        <script>
            alert("Seller ID is missing!");
            history.back();
        </script>
        """)
    else:
        query = """
            UPDATE seller
            SET username=%s, phone=%s
            WHERE seller_id=%s
        """

        values = (username, number, seller_id)

        cur.execute(query, values)
        con.commit()

        if cur.rowcount >= 0:
            print(f"""
            <script>
                alert("Profile Updated Successfully!");
                window.location.href="dashboard.py?idd={seller_id}";
            </script>
            """)
if change_password is not None:

    cur.execute(
        "SELECT password FROM seller WHERE seller_id=%s",
        (seller_id,)
    )

    result = cur.fetchone()

    if not result:
        print("""
        <script>
            alert("Seller account not found");
            history.back();
        </script>
        """)

    elif current_password != result[0]:
        print("""
        <script>
            alert("Current password is incorrect");
            history.back();
        </script>
        """)

    elif new_password != confirm_password:
        print("""
        <script>
            alert("New password and confirm password do not match");
            history.back();
        </script>
        """)

    elif not new_password:
        print("""
        <script>
            alert("Please enter a new password");
            history.back();
        </script>
        """)

    else:
        cur.execute("""
            UPDATE seller
            SET password=%s
            WHERE seller_id=%s
        """, (new_password, seller_id))

        con.commit()

        print(f"""
        <script>
            alert("Password Updated Successfully");
            location.href="dashboard.py?idd={seller_id}";
        </script>
        """)
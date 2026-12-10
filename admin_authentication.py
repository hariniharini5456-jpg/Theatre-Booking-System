#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, string, random, pymysql, smtplib
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()

form = cgi.FieldStorage()

seller_id = form.getfirst("id", "")

q = """
    SELECT * FROM seller
    WHERE LOWER(status) = 'pending'
"""
cur.execute(q)
data = cur.fetchall()
print("""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>

    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</head>

<style>
body{
    font-family: Arial, sans-serif;
    background:#f5f5f5;
    padding:20px;
}

h2{
    text-align:center;
    margin-bottom:20px;
}

table{
    width:100%;
    border-collapse:collapse;
    background:white;
}

table th{
    background:#007bff;
    color:white;
    padding:12px;
}

table td{
    padding:10px;
    border:1px solid #ddd;
    text-align:center;
}

img{
    width:60px;
    height:60px;
    border-radius:5px;
}

.btn{
    padding:8px 15px;
    border:none;
    color:white;
    cursor:pointer;
    border-radius:5px;
}

.approve{
    background:green;
}

.reject{
    background:red;
}
</style>
</head>
<body>

<h2>seller Approval List</h2>

<table border="1">

    <tr>
      <th>SN</th>
<th>Seller ID</th>
<th>Username</th>
<th>Email</th>
<th>Phone</th>
<th>State</th>
<th>City</th>
<th>Pincode</th>
<th>Status</th>
<th>Created At</th>
<th>Password</th>
<th>Logo</th>
<th>Action</th>
    </tr>

""")

sn = 0
for i in data:
    Name = str(i[1] or "")       # username
    Phone = str(i[3] or "")     # phone
    Email = str(i[2] or "")     # email

    formatted_date = (
        i[9].strftime("%d-%m-%Y")
        if hasattr(i[9], "strftime")
        else str(i[9]) if i[9] else "N/A"
    )

    sn += 1

    print(f"""
    <tr>
        <td>{sn}</td>
        <td>{i[0]}</td>
        <td>{i[1] or "Not Generated"}</td>
        <td>{i[2]}</td>
        <td>{i[3]}</td>
        <td>{i[4]}</td>
        <td>{i[5]}</td>
        <td>{i[6]}</td>
        <td>{i[8]}</td>
        <td>{i[10].strftime("%d-%m-%Y") if i[10] else "N/A"}</td>
        <td>{i[9] or "Not Generated"}</td>
        <td>{i[7] or ""}</td>
        <td>
            <button type="button" class="btn btn-primary"
                data-bs-toggle="modal"
                data-bs-target="#myModal{i[0]}">
                Generate
            </button>
        </td>
    </tr>
    """)

    def generate_random_string(length):
        character = string.ascii_letters
        numbers = string.digits
        random_chars = random.choices(character + numbers, k=length)
        return ''.join(random_chars)


    user_number = i[0]
    username = f"Welcome{user_number}"
    password = Name[:2] + Phone[1:4] + generate_random_string(6)

    print(f"""
    <div class="modal fade" id="myModal{i[0]}" tabindex="-1">
        <div class="modal-dialog">
            <div class="modal-content">
                <form method="post">
                    <div class="modal-header">
                        <h5 class="modal-title">Password Generation</h5>
                        <button type="button" class="btn-close"
                                data-bs-dismiss="modal"></button>
                    </div>

                    <div class="modal-body">
                    <input type="hidden" name="id" value="{i[0]}">
                    
                        <label>Username</label>
                        <input type="text" class="form-control"
                               name="username" value="{username}">

                        <label>Password</label>
                        <input type="password" class="form-control"
                               name="password" value="{password}">

                        <input type="hidden" name="email" value="{i[2]}">
                    </div>

                    <div class="modal-footer">
                        <input type="submit" name="submit" value="Accepted"
                               class="btn btn-success">
                        <input type="submit" name="reject" value="Rejected"
                               class="btn btn-danger">
                    </div>
                </form>
            </div>
        </div>
    </div>
    """)
print("""
   </table>

   </body>
   </html>
   """)

username = form.getvalue("username")
password = form.getvalue("password")
Email = form.getvalue("email")
submit = form.getvalue("submit")
reject = form.getvalue("reject")
seller_id = form.getfirst("id", "")
if submit is not None and seller_id:

    cur.execute("""
        UPDATE seller
        SET username=%s, password=%s, status='Accepted'
        WHERE seller_id=%s
    """, (username, password, seller_id))

    updated_rows = cur.rowcount
    con.commit()

    if updated_rows > 0:

        cur.execute(
            "SELECT * FROM seller WHERE seller_id=%s",
            (seller_id,)
        )
        res = cur.fetchone()

        if res:
            fromadd = "hariniharini5456@gmail.com"
            ppassword = "mzyz yvqp uohe eqbq"
            toadd = Email

            subject = "Seller Account Approved"

            body = f"""Hello {Email},

Your seller account has been approved.

User ID: {seller_id}
Username: {username}
Password: {password}

Thank you."""

            msg = f"Subject: {subject}\n\n{body}"

            try:
                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(fromadd, ppassword)
                server.sendmail(fromadd, toadd, msg)
                server.quit()

                print(f"""
                <script>
                    alert("Seller accepted and email sent successfully");
                    location.href = "admin_authentication.py";
                </script>
                """)

            except Exception as err:
                print(f"""
                <script>
                    alert("Database updated, but email failed to send");
                    location.href = "admin_authentication.py";
                </script>
                """)
        else:
            print("Seller record not found after update.")

    else:
        print("""
        <script>
            alert("No row updated. Check the seller ID and database values.");
            history.back();
        </script>
        """)
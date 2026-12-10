#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import sys
sys.stdout.reconfigure(encoding="utf-8")
import cgi, cgitb, string, random, pymysql, smtplib
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()

form = cgi.FieldStorage()
# Dashboard Counts
cur.execute("SELECT COUNT(*) FROM userlogin")
total_users = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM seller")
total_sellers = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM seller WHERE status='Pending'")
pending_sellers = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM seller WHERE status='Approved'")
approved_sellers = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM seller WHERE status='Rejected'")
rejected_sellers = cur.fetchone()[0]


# Fetch Accepted Sellers
cur.execute("""
SELECT seller_id, username, email, phone, status
FROM seller
WHERE status='Accepted'
""")

accepted_sellers = cur.fetchall()


# Fetch Rejected Sellers
cur.execute("""
SELECT seller_id, username, email, phone, status
FROM seller
WHERE status='Rejected'
""")

rejected_sellers_list = cur.fetchall()

# Seller Authentication History Table
cur.execute("""
CREATE TABLE IF NOT EXISTS seller_auth_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    seller_id INT,
    seller_name VARCHAR(150),
    action VARCHAR(50),
    status VARCHAR(30),
    action_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cur.execute("""
SELECT history_id, seller_id, seller_name, action, status, action_date
FROM seller_auth_history
ORDER BY action_date DESC
""")

history = cur.fetchall()
print("""
<!DOCTYPE html>
<html>
<head>
<title>Admin Dashboard - MovieX</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: Arial, sans-serif;
}

body {
    background: #f4f6f9;
    display: flex;
}

/* SIDEBAR */
.sidebar {
    width: 240px;
    height: 100vh;
    background: #17243a;
    color: white;
    position: fixed;
    padding: 25px 15px;
}

.sidebar h2 {
    text-align: center;
    margin-bottom: 35px;
    color: #ff4d5a;
}

.sidebar a {
    display: block;
    padding: 15px;
    margin: 8px 0;
    text-decoration: none;
    color: white;
    border-radius: 8px;
    cursor: pointer;
}

.sidebar a:hover {
    background: #ff4d5a;
}

/* MAIN CONTENT */
.main {
    margin-left: 240px;
    width: calc(100% - 240px);
    padding: 30px;
}

.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}

.header h1 {
    color: #17243a;
}

.header span {
    color: #ff4d5a;
    font-weight: bold;
}

/* SECTION */
.section {
    display: none;
}

.section.active {
    display: block;
}

/* CARDS */
.cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 25px 0;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.08);
}

.card h3 {
    color: #555;
    margin-bottom: 15px;
}

.card h2 {
    color: #17243a;
    font-size: 32px;
}

.card p {
    color: #888;
    margin-top: 10px;
}

/* MANAGEMENT CARDS */
.management {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
    margin-top: 25px;
}

.management-card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.08);
}

.management-card h3 {
    margin-bottom: 12px;
    color: #17243a;
}

.management-card p {
    color: #666;
    margin-bottom: 15px;
}

.management-card a {
    display: inline-block;
    background: #ff4d5a;
    color: white;
    padding: 10px 18px;
    border-radius: 6px;
    text-decoration: none;
}

/* TABLE */
.table-container {
    overflow-x: auto;
    background: white;
    padding: 20px;
    border-radius: 12px;
    margin-top: 20px;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th {
    background: #17243a;
    color: white;
    padding: 14px;
    text-align: left;
}

td {
    padding: 14px;
    border-bottom: 1px solid #eee;
}

tr:hover {
    background: #f4f6f9;
}

/* STATUS */
.pending {
    color: orange;
    font-weight: bold;
}

.approved {
    color: green;
    font-weight: bold;
}

.rejected {
    color: red;
    font-weight: bold;
}

/* RESPONSIVE */
@media(max-width: 900px) {
    .cards {
        grid-template-columns: repeat(2, 1fr);
    }

    .management {
        grid-template-columns: 1fr;
    }
}

@media(max-width: 600px) {
    .sidebar {
        width: 180px;
    }

    .main {
        margin-left: 180px;
        width: calc(100% - 180px);
        padding: 15px;
    }

    .cards {
        grid-template-columns: 1fr;
    }
}
</style>
</head>

<body>

<!-- SIDEBAR -->
<div class="sidebar">
 
 <h2>MovieX Admin</h2>

    <a onclick="showSection('dashboard')">Dashboard</a>

    <a href="admin_authentication.py">
        Approve Sellers
    </a>

    
<a onclick="showSection('history')">
    Authentication History
</a>
    <a href="login.py">
        Logout
    </a>

</div>

<!-- MAIN CONTENT -->
<div class="main">

    <div class="header">
        <h1>Admin Dashboard</h1>
        <span>Administrator</span>
    </div>
""")
print("""
<!-- DASHBOARD SECTION -->
<div id="dashboard" class="section active">

    <h2>Dashboard Overview</h2>
    <p>Welcome to MovieX Admin Management Panel.</p>

    <div class="cards">

        <div class="card">
            <h3>Total Users</h3>
            <h2>""" + str(total_users) + """</h2>
            <p>Registered users</p>
        </div>

        <div class="card">
            <h3>Total Sellers</h3>
            <h2>""" + str(total_sellers) + """</h2>
            <p>Registered sellers</p>
        </div>

        <div class="card">
            <h3>Pending Sellers</h3>
            <h2>""" + str(pending_sellers) + """</h2>
            <p>Waiting for approval</p>
        </div>

        <div class="card">
            <h3>Approved Sellers</h3>
            <h2>""" + str(approved_sellers) + """</h2>
            <p>Authorized sellers</p>
        </div>

        <div class="card">
            <h3>Rejected Sellers</h3>
            <h2>""" + str(rejected_sellers) + """</h2>
            <p>Rejected seller accounts</p>
        </div>

    </div>

    <div class="management">

        <div class="management-card">
            <h3>User Management</h3>
            <p>View registered users and manage user information.</p>
            <a onclick="showSection('users')">View Users</a>
        </div>

        <div class="management-card">
            <h3>Seller Management</h3>
            <p>View seller accounts and their current approval status.</p>
            <a onclick="showSection('sellers')">View Sellers</a>
        </div>

        <div class="management-card">
            <h3>Seller Authentication</h3>
            <p>Review seller registration requests and approve or reject them.</p>
            <a href="admin_authentication.py">Manage Sellers</a>
        </div>

    </div>

</div>


<!-- USER OVERVIEW SECTION -->
<div id="users" class="section">

    <h2>User Overview</h2>
    <p>Registered User Statistics</p>

    <div class="cards">

        <div class="card">
            <h3>Total Registered Users</h3>
            <h2>""" + str(total_users) + """</h2>
            <p>Users registered in MovieX</p>
        </div>

    </div>

</div>


<!-- SELLER OVERVIEW SECTION -->
<div id="sellers" class="section">

    <h2>Seller Overview</h2>
    <p>Seller Registration and Authentication Statistics</p>

    <div class="cards">

        <div class="card">
            <h3>Total Sellers</h3>
            <h2>""" + str(total_sellers) + """</h2>
            <p>Total registered sellers</p>
        </div>

        <div class="card">
            <h3>Pending Sellers</h3>
            <h2>""" + str(pending_sellers) + """</h2>
            <p>Waiting for admin approval</p>
        </div>

        <div class="card">
            <h3>Approved Sellers</h3>
            <h2>""" + str(approved_sellers) + """</h2>
            <p>Approved seller accounts</p>
        </div>

        <div class="card">
            <h3>Rejected Sellers</h3>
            <h2>""" + str(rejected_sellers) + """</h2>
            <p>Rejected seller accounts</p>
        </div>

    </div>

</div>
""")
print("""
<div class="section" id="history">

<h2>Seller Authentication History</h2>

<h3 style="margin-top:25px;color:green;">
Accepted Sellers
</h3>

<div class="table-container">
<table>
<tr>
<th>Seller ID</th>
<th>Username</th>
<th>Email</th>
<th>Phone</th>
<th>Status</th>
</tr>
""")

for row in accepted_sellers:
    print("""
<tr>
<td>""" + str(row[0]) + """</td>
<td>""" + str(row[1]) + """</td>
<td>""" + str(row[2]) + """</td>
<td>""" + str(row[3]) + """</td>
<td style="color:green;font-weight:bold;">""" + str(row[4]) + """</td>
</tr>
""")

print("""
</table>
</div>

<h3 style="margin-top:30px;color:red;">
Rejected Sellers
</h3>

<div class="table-container">
<table>
<tr>
<th>Seller ID</th>
<th>Username</th>
<th>Email</th>
<th>Phone</th>
<th>Status</th>
</tr>
""")

for row in rejected_sellers_list:
    print("""
<tr>
<td>""" + str(row[0]) + """</td>
<td>""" + str(row[1]) + """</td>
<td>""" + str(row[2]) + """</td>
<td>""" + str(row[3]) + """</td>
<td style="color:red;font-weight:bold;">""" + str(row[4]) + """</td>
</tr>
""")

print("""
</table>
</div>

</div>
""")

print("""
        </table>

    </div>

</div>

</div>

<!-- JAVASCRIPT -->
<script>

function showSection(sectionId) {

    let sections = document.querySelectorAll(".section");

    sections.forEach(function(section) {
        section.classList.remove("active");
    });

    let selectedSection = document.getElementById(sectionId);

    if (selectedSection) {
        selectedSection.classList.add("active");
    }
}

</script>

</body>
</html>
""")

cur.close()
con.close()
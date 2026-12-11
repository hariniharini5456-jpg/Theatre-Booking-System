import os
import pymysql
from flask import Flask, request, render_template_string

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", 4000)),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        ssl={"check_hostname": False}
    )

HTML = """
<h2>MovieX Login</h2>
<form method="POST">
    <select name="role">
        <option value="user">User</option>
        <option value="seller">Seller</option>
    </select>
    <input name="email" placeholder="Email" required>
    <input name="password" type="password" placeholder="Password" required>
    <button type="submit">Login</button>
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        con = get_db()
        cur = con.cursor()

        if role == "user":
            cur.execute(
                "SELECT user_id FROM userlogin WHERE email=%s AND password_hash=%s",
                (email, password)
            )

        else:
            cur.execute(
                "SELECT seller_id FROM seller WHERE email=%s AND password=%s",
                (email, password)
            )

        result = cur.fetchone()
        cur.close()
        con.close()

        if result:
            message = f"{role.title()} login successful! ID: {result[0]}"
        else:
            message = "Invalid email or password"

    return render_template_string(HTML, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
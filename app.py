import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Theatre Booking Backend is Running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
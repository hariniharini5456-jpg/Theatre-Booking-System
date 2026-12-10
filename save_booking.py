
#!C:/Python311/python.exe

import cgi
import json
import pymysql
import traceback
import secrets
import re
from datetime import datetime
from decimal import Decimal

print("Content-Type: application/json; charset=utf-8")
print()

form = cgi.FieldStorage()

def get_value(name, default=""):
    return form.getfirst(name, default).strip()

def respond(data):
    print(json.dumps(data))

try:
    # Get booking details from the payment page
    movie_name = get_value("movie")
    theatre_name = get_value("theatre")
    show_date = get_value("date")
    show_time = get_value("time")
    screen_name = get_value("screen", "Screen 2")
    seats = get_value("seats")
    payment_method = get_value("payment_method")
    demo_code = get_value("demo_code")

    # Validate required fields
    if not all([
        movie_name, theatre_name, show_date,
        show_time, seats, payment_method
    ]):
        raise ValueError("Some booking details are missing.")

    # Expected date format: YYYY-MM-DD
    datetime.strptime(show_date, "%Y-%m-%d")

    seat_list = [s.strip().upper() for s in seats.split(",")]

    if not seat_list or len(seat_list) > 8:
        raise ValueError("Select between 1 and 8 seats.")

    if len(set(seat_list)) != len(seat_list):
        raise ValueError("Duplicate seats are not allowed.")

    if not all(re.fullmatch(r"[A-G][1-8]", s) for s in seat_list):
        raise ValueError("Invalid seat selection.")

    # This is only a demo payment check
    if demo_code != "123456":
        raise ValueError("Invalid demo payment code.")

    if payment_method not in ("UPI", "Card"):
        raise ValueError("Invalid payment method.")

    # Server calculates the total
    ticket_count = len(seat_list)
    ticket_rate = Decimal("180.00")
    convenience_fee = Decimal("20.00")
    total_amount = ticket_rate * ticket_count + convenience_fee

    booking_ref = "MX" + secrets.token_hex(4).upper()

    # Connect to the existing MovieX database
    con = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="theatre",
        charset="utf8mb4"
    )

    try:
        with con.cursor() as cur:
            sql = """
                INSERT INTO bookings (
                    movie_name, theatre_name, show_date, show_time,
                    seats, ticket_count, total_amount,
                    payment_method, payment_status
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            cur.execute(sql, (
                movie_name,
                theatre_name,
                show_date,
                show_time,
                ", ".join(seat_list),
                ticket_count,
                str(total_amount),
                payment_method,
                "DEMO_SUCCESS"
            ))

            booking_id = cur.lastrowid

        con.commit()

        respond({
            "success": True,
            "booking_id": booking_id,
            "booking_ref": booking_ref,
            "message": "Demo booking saved successfully."
        })

    finally:
        con.close()

except ValueError as e:
    respond({"success": False, "message": str(e)})

except Exception:
    # Development debugging only; remove detailed errors in production.
    traceback.print_exc(file=__import__("sys").stderr)
    respond({
        "success": False,
        "message": "Could not save booking. Check the MySQL connection and table columns."
    })

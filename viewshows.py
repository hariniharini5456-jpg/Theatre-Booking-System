#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe

import sys
sys.stdout.reconfigure(encoding="utf-8")

print("Content-Type: text/html; charset=UTF-8\r\n\r\n")

import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

seller_id = form.getfirst("idd", "")

if not seller_id.isdigit() or int(seller_id) <= 0:
    print("""
    <script>
        alert("Seller ID missing");
        window.location.href="login.py";
    </script>
    """)
    raise SystemExit

cur.execute("""
    SELECT
        ms.show_id,
        ms.movie_id,
        m.movie_title,
        m.movie_poster,
        ms.theatre_id,
        t.theatre_name,
        t.city,
        t.area,
        ms.screen_name,
        ms.show_date,
        ms.show_time,
        ms.ticket_price,
        ms.total_seats,
        ms.available_seats

    FROM movieshow ms

    INNER JOIN movie_reg m
        ON ms.movie_id = m.id

    INNER JOIN add_theatres t
        ON ms.theatre_id = t.theatre_id

    WHERE m.seller_id = %s
      AND t.seller_id = %s

    ORDER BY ms.show_id DESC
""", (seller_id, seller_id))

res = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
    <title>View Products - MovieX</title>

    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <style>
     body {
    margin: 0;
    min-height: 100vh;
    font-family: Arial, sans-serif;
    color: #f5f8ff;
    background: radial-gradient(ellipse at top left, #092746, #020b16 55%, #01060d);
}

.page-title {
    width: 94%;
    max-width: 1500px;
    margin: 35px auto 25px;
    color: #fff;
    font-size: 30px;
    font-weight: 800;
}

.page-title span {
    color: #1685ff;
}

.product-grid {
    width: 94%;
    max-width: 1500px;
    margin: auto;
    padding: 0 0 45px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
    gap: 24px;
}

.product-card {
    min-width: 0;
    overflow: hidden;
    padding: 0;
    border: 1px solid #193653;
    border-radius: 15px;
    background: linear-gradient(155deg, #0b1d31, #061321);
    box-shadow: 0 12px 32px rgba(0, 0, 0, .24);
    transition: transform .25s ease, border-color .25s ease;
}

.product-card:hover {
    transform: translateY(-5px);
    border-color: #1685ff;
}

.poster-wrap {
    position: relative;
    overflow: hidden;
}

.product {
    display: block;
    width: 100%;
    height: 270px;
    object-fit: cover;
    background: #10253b;
    border-bottom: 1px solid #193653;
}

.product-badge {
    position: absolute;
    top: 12px;
    left: 12px;
    padding: 6px 10px;
    border: 1px solid #28547a;
    border-radius: 20px;
    background: rgba(3, 20, 38, .9);
    color: #67b5ff;
    font-size: 11px;
    font-weight: 700;
}

.card-body {
    padding: 17px;
}

.card-body h3 {
    margin: 0 0 15px;
    color: #fff;
    font-size: 21px;
    font-weight: 750;
    overflow-wrap: anywhere;
}

.product-details p {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
    margin: 0;
    padding: 10px 0;
    border-bottom: 1px solid rgba(112, 157, 202, .13);
    font-size: 13px;
}

.product-details span {
    color: #a9bfd8;
}

.product-details strong {
    color: #eaf4ff;
    text-align: right;
    overflow-wrap: anywhere;
}

.price-section {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 17px 0;
}

.price-section small {
    color: #9cb6d2;
    font-size: 12px;
}

.price-section h4 {
    margin: 5px 0 0;
    color: #55aaff;
    font-size: 25px;
    font-weight: 800;
}

.cart-link {
    display: block;
    margin-bottom: 10px;
    text-decoration: none;
}

.cart-btn,
.buy-btn {
    width: 100%;
    min-height: 43px;
    border-radius: 9px;
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    transition: .2s ease;
}

.cart-btn {
    border: 1px solid #2a4b6c;
    background: #102a46;
    color: #eaf4ff;
}

.cart-btn:hover {
    background: #19436c;
}

.buy-btn {
    border: none;
    background: linear-gradient(100deg, #087cff, #1764e8);
    color: #fff;
}

.buy-btn:hover {
    background: linear-gradient(100deg, #2991ff, #287aff);
}

/* Buy Now modal */
#buyModal .modal-content {
    overflow: hidden;
    border: 1px solid #244666;
    border-radius: 16px;
    background: #071629;
    color: #f4f8ff;
}

#buyModal .modal-header,
#buyModal .modal-footer {
    border-color: #1d3550;
}

#buyModal .modal-title,
#buyModal .form-label {
    color: #f4f8ff;
}

#buyModal .btn-close-white {
    filter: none;
}

.modal-product-preview {
    margin-bottom: 22px;
    text-align: center;
}

.modal-product-preview img {
    width: 150px;
    height: 150px;
    object-fit: cover;
    border: 1px solid #31577e;
    border-radius: 12px;
}

.modal-product-preview h4 {
    margin-top: 12px;
    color: #fff;
    font-size: 20px;
}

#buyModal .form-control {
    border: 1px solid #2a4562;
    background: #0d2036;
    color: #fff;
}

.payment-option {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 12px;
    color: #d8e6f7;
}

.payment-option label {
    cursor: pointer;
}

.modal-cancel,
.modal-order-btn {
    padding: 10px 18px;
    border-radius: 9px;
    font-weight: 700;
}

.modal-cancel {
    border: 1px solid #35516e;
    background: #10243b;
    color: #eaf4ff;
}

.modal-order-btn {
    border: none;
    background: #087cff;
    color: white;
}

@media (max-width: 600px) {
    .page-title {
        margin-top: 24px;
        font-size: 25px;
    }

    .product-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
    }

    .product {
        height: 175px;
    }

    .card-body {
        padding: 11px;
    }

    .card-body h3 {
        font-size: 16px;
    }

    .product-details p {
        font-size: 11px;
        gap: 5px;
    }

    .price-section h4 {
        font-size: 21px;
    }

    .cart-btn,
    .buy-btn {
        min-height: 39px;
        font-size: 11px;
    }
}
    </style>
</head>
""")
print("""
<body>

<h1 class="page-title">Explore <span>MovieX</span></h1>

<div class="container product-grid">
""")

# Product cards must be printed here
if res:

    for row in res:
        print(f"""
            <div class="card product-card">

                <div class="poster-wrap">

                    <img src="uploads/{row[3]}" class="product"
                         alt="{row[2]}">

                    <span class="product-badge">
                        Show ID: {row[0]}
                    </span>

                </div>

                <div class="card-body">

                    <h3>{row[2]}</h3>

                    <div class="product-details">

                        <p>
                            <span>Theatre</span>
                            <strong>{row[5]}</strong>
                        </p>

                        <p>
                            <span>Location</span>
                            <strong>{row[6]}, {row[7]}</strong>
                        </p>

                        <p>
                            <span>Screen</span>
                            <strong>{row[8]}</strong>
                        </p>

                        <p>
                            <span>Show Date</span>
                            <strong>{row[9]}</strong>
                        </p>

                        <p>
                            <span>Show Time</span>
                            <strong>{row[10]}</strong>
                        </p>

                        <p>
                            <span>Ticket Price</span>
                            <strong>₹{row[11]}</strong>
                        </p>

                        <p>
                            <span>Total Seats</span>
                            <strong>{row[12]}</strong>
                        </p>

                        <p>
                            <span>Available Seats</span>
                            <strong>{row[13]}</strong>
                        </p>

                    </div>

                </div>

            </div>
            """)

else:

    print("""
        <div class="text-center text-white p-5">
            <h3>No Movie Shows Available</h3>
            <p>Check back later for upcoming shows.</p>
        </div>
        """)
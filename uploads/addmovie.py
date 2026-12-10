#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()
seller_id=form.getvalue('idd')
print("""
<!Doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Register form</title>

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
    background: linear-gradient(135deg, #061326, #0b1f3a, #102d52);
    min-height: 100vh;
    padding: 20px;
    color: #eaf2ff;
}

/* Registration Form */
form {
    width: 100%;
    max-width: 500px;
    margin: 40px auto;
    padding: 35px;
    background: linear-gradient(145deg, #10233d, #0b1a2e);
    border: 1px solid rgba(96, 165, 250, 0.25);
    border-radius: 18px;
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.35);
}

/* Labels */
label {
    display: block;
    margin-top: 18px;
    margin-bottom: 7px;
    color: #dce9fb;
    font-size: 14px;
    font-weight: 600;
}

/* Inputs and Select */
input,
select {
    width: 100%;
    padding: 13px 14px;
    margin-top: 5px;
    background: #09172a;
    color: #f1f5f9;
    border: 1px solid #294563;
    border-radius: 9px;
    outline: none;
    font-size: 14px;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

input::placeholder {
    color: #8296b0;
}

input:focus,
select:focus {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
}

/* Select Options */
select option {
    background: #10233d;
    color: #ffffff;
}

/* Agreement Checkbox */
.agree {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 22px 0;
}

.agree input[type="checkbox"] {
    width: 17px;
    height: 17px;
    flex-shrink: 0;
    margin: 0;
    accent-color: #3b82f6;
    cursor: pointer;
}

.agree label {
    margin: 0;
    color: #bdcce0;
    font-size: 13px;
    font-weight: normal;
    line-height: 1.5;
    cursor: pointer;
}

/* Submit Button */
input[type="submit"] {
    width: 100%;
    padding: 14px;
    margin-top: 10px;
    background: linear-gradient(135deg, #2563eb, #0875f5);
    color: #ffffff;
    border: none;
    border-radius: 9px;
    cursor: pointer;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 0.3px;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.25);
    transition: all 0.25s ease;
}

input[type="submit"]:hover {
    background: linear-gradient(135deg, #1d4ed8, #2563eb);
    box-shadow: 0 8px 24px rgba(37, 99, 235, 0.4);
    transform: translateY(-2px);
}

input[type="submit"]:active {
    transform: translateY(0);
}

/* Mobile Responsive */
@media (max-width: 600px) {
    body {
        padding: 12px;
    }

    form {
        max-width: 100%;
        margin: 20px auto;
        padding: 24px 20px;
        border-radius: 14px;
    }

    input,
    select {
        padding: 12px;
        font-size: 14px;
    }
}

  </style>
  <body>
    <form method="post" enctype="multipart/form-data" onsubmit="return validateForm();">
      <label>Product Name</label>
      <input
        type="text"
        id="product_name"
        name="product_name"
        placeholder="Enter Product Name" />

      <label>Product Image</label>
      <input type="file" id="product_image" name="product_image" />

      <label>Category</label>
      <select id="category" name="category">
        <option value="">Select Category</option>
        <option>Electronics</option>
        <option>Fashion</option>
        <option>Books</option>
        <option>Home & Kitchen</option>
        <option>Beauty</option>
      </select>

      <label>Original Price</label>
      <input
        type="text"
        id="original_price"
        name="original_price"
        placeholder="Enter Original Price" />
      <small id="price_error"></small>

      <label>Stock</label>
      <input type="text" id="stock" name="stock" placeholder="Enter Stock" />
      <small id="stock_error"></small>

      <label>GST Rate (%)</label>
      <input type="text" id="gst_rate" name="gst_rate" placeholder="Enter GST" />

      <label>Final Price</label>
      <input type="text" id="final_price" name="final_price" readonly/>

      <br /><br />

      <div class="agree">
        <input type="checkbox" id="agree" name="agree" />
        <label for="agree"
          >I agree that the information provided is correct.</label
        >
      </div>

      <input type="submit" value="Submit" id="submit" name="submit" />
    </form>
    <script>
  function calculateFinalPrice() {
    let original = parseFloat(document.getElementById("original_price").value) || 0;
    let gst = parseFloat(document.getElementById("gst_rate").value) || 0;

    let finalPrice = original + (original * gst / 100);

    document.getElementById("final_price").value = finalPrice.toFixed(2);
}

function validateForm() {

    let product_name = document.getElementById("product_name").value.trim();
    let product_image = document.getElementById("product_image").value;
    let category = document.getElementById("category").value;
    let price = document.getElementById("original_price").value.trim();
    let stock = document.getElementById("stock").value.trim();
    let gst = document.getElementById("gst_rate").value.trim();
    let final_price = document.getElementById("final_price").value.trim();

    let productPattern = /^[A-Za-z0-9 ]{3,50}$/;

    if (product_name == "") {
        alert("Please enter Product Name");
        return false;
    }

    if (!productPattern.test(product_name)) {
        alert("Product Name must contain 3 to 50 letters or numbers");
        return false;
    }

    if (product_image == "") {
        alert("Please select Product Image");
        return false;
    }

    if (category == "") {
        alert("Please select Category");
        return false;
    }

    let pricePattern = /^[1-9][0-9]{0,6}$/;

    if (!pricePattern.test(price)) {
        alert("Enter valid Price");
        return false;
    }

    let stockPattern = /^[1-9][0-9]{0,4}$/;

    if (!stockPattern.test(stock)) {
        alert("Enter valid Stock");
        return false;
    }

    let gstPattern = /^(0|5|12|18|28)$/;

    if (!gstPattern.test(gst)) {
        alert("Enter GST as 0, 5, 12, 18 or 28");
        return false;
    }

    calculateFinalPrice();

    final_price = document.getElementById("final_price").value.trim();

    if (final_price == "" || parseFloat(final_price) <= 0) {
        alert("Final Price is invalid");
        return false;
    }

    if (!document.getElementById("agree").checked) {
        alert("Please agree before submitting.");
        return false;
    }

    return true;
}
</script>
  </body>
</html>

""")
product_name = form.getvalue("product_name")
category = form.getvalue("category")
original_price = form.getvalue("original_price")
stock = form.getvalue("stock")
gst_rate = form.getvalue("gst_rate")
final_price = form.getvalue("final_price")

submit = form.getvalue("submit")

if submit != None:
    photo = form["product_image"]
    fn = photo.filename
    open("uploads/" + fn, "wb").write(photo.file.read())

    query = """
    INSERT INTO add_product
    (product_name, product_image, category, original_price, stock, gst_rate, final_price)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """
    values = (
        product_name,
        fn,
        category,
        original_price,
        stock,
        gst_rate,
        final_price
    )
    cur.execute(query, values)
    con.commit()

    print(f"""
        <script>
        alert('Product added Successfully');
        window.location.href="addproduct_detail.py?idd={seller_id}"
        </script>
        """)


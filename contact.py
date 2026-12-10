#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql, smtplib
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

print("""
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Dashboard</title>
    <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" />
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  </head>
  <style>
    
     
<style>

/* =========================================
   GLOBAL
========================================= */

/* =========================
           GLOBAL
        ========================= */

      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      body {
        font-family: Arial, Helvetica, sans-serif;
        background: #020b14;
        color: #ffffff;
        min-height: 100vh;
      }

      a {
        text-decoration: none;
      }

      button,
      input,
      select {
        font-family: inherit;
      }

      /* =========================
           HEADER
        ========================= */

      .moviex-header {
        height: 70px;
        background: #020b14;
        border-bottom: 1px solid #173047;

        display: flex;
        align-items: center;
        justify-content: space-between;

        padding: 0 6%;
        position: sticky;
        top: 0;
        z-index: 1000;
      }

      .logo {
        font-size: 30px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -1px;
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
        color: #ffffff;
        font-size: 15px;
        transition: 0.3s;
        position: relative;
      }

      .nav-menu a:hover {
        color: #ff2638;
      }

      .nav-menu a.active {
        color: #ff2638;
      }

      .nav-menu a.active::after {
        content: "";
        position: absolute;
        left: 0;
        bottom: -24px;

        width: 100%;
        height: 3px;

        background: #ff2638;
        border-radius: 5px;
      }

      .header-right {
        display: flex;
        align-items: center;
        gap: 18px;
      }

      .search-icon {
        width: 44px;
        height: 44px;

        border-radius: 50%;
        border: 1px solid #28445b;

        display: flex;
        align-items: center;
        justify-content: center;

        color: #ffffff;
        font-size: 18px;

        transition: 0.3s;
      }

      .search-icon:hover {
        border-color: #ff2638;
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
        font-size: 19px;
      }

      /* ======================

/* =========================================
   DASHBOARD
========================================= */

.dashboard {
    display: flex;
    width: 100%;
    min-height: 100vh;
    color: #fff;
}


        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Poppins', sans-serif;
            background: #000;
            color: #fff;
            min-height: 100vh;
        }

        /* ==============================
           MAIN CONTACT SECTION
        ============================== */

        .contact-section {
            width: 100%;
            min-height: 100vh;
            padding: 70px 6%;
            background:
                radial-gradient(circle at top right,
                rgba(255, 0, 0, 0.08),
                transparent 35%),
                #000;
        }

        /* ==============================
           HEADING
        ============================== */

        .contact-heading {
            text-align: center;
            margin-bottom: 55px;
        }

        .small-title {
            color: #ff1e2d;
            font-size: 14px;
            font-weight: 600;
            letter-spacing: 5px;
            margin-bottom: 12px;
        }

        .contact-heading h1 {
            font-size: 55px;
            font-weight: 700;
            line-height: 1.2;
            margin-bottom: 18px;
        }

        .contact-heading h1 span {
            color: #ff1e2d;
        }

        .heading-line {
            width: 90px;
            height: 4px;
            background: #ff1e2d;
            margin: 0 auto 20px;
            border-radius: 10px;
        }

        .contact-heading p {
            color: #a9a9a9;
            font-size: 17px;
            line-height: 1.8;
            max-width: 700px;
            margin: auto;
        }

        /* ==============================
           MAIN CONTAINER
        ============================== */

        .contact-container {
            max-width: 1250px;
            margin: auto;

            display: grid;
            grid-template-columns: 0.9fr 1.1fr;
            gap: 25px;
        }

        /* ==============================
           CARDS
        ============================== */

        .contact-card {
            background: #080808;
            border: 1px solid #292929;
            border-radius: 18px;
            padding: 38px;
        }

        .contact-card:hover {
            border-color: rgba(255, 30, 45, 0.6);
            transition: 0.3s ease;
        }

        .contact-card h2 {
            font-size: 28px;
            font-weight: 600;
            margin-bottom: 10px;
        }

        .contact-card h2 span {
            color: #ff1e2d;
        }

        .card-description {
            color: #999;
            font-size: 14px;
            margin-bottom: 30px;
            line-height: 1.7;
        }

        /* ==============================
           INFORMATION ITEMS
        ============================== */

        .info-item {
            display: flex;
            align-items: center;
            gap: 22px;

            padding: 20px 0;

            border-bottom: 1px solid #222;
        }

        .info-item:last-child {
            border-bottom: none;
        }

        .info-icon {
            min-width: 58px;
            width: 58px;
            height: 58px;

            display: flex;
            align-items: center;
            justify-content: center;

            border-radius: 50%;

            background: rgba(255, 30, 45, 0.12);
            color: #ff1e2d;

            font-size: 22px;
        }

        .info-content h3 {
            color: #ff1e2d;
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 4px;
        }

        .info-content p {
            color: #ddd;
            font-size: 15px;
            line-height: 1.6;
            word-break: break-word;
        }

        /* ==============================
           FORM
        ============================== */

        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 18px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        .form-group label {
            display: block;
            font-size: 14px;
            font-weight: 500;
            margin-bottom: 8px;
            color: #eee;
        }

        .input-box {
            position: relative;
        }

        .input-box i {
            position: absolute;
            left: 16px;
            top: 50%;
            transform: translateY(-50%);

            color: #777;
            font-size: 16px;

            pointer-events: none;
        }

        .input-box input,
        .input-box select,
        .input-box textarea {
            width: 100%;

            background: #111;
            color: #fff;

            border: 1px solid #333;
            border-radius: 10px;

            padding: 14px 16px 14px 45px;

            font-family: 'Poppins', sans-serif;
            font-size: 14px;

            outline: none;

            transition: 0.3s ease;
        }

        .input-box select {
            appearance: auto;
            cursor: pointer;
        }

        .input-box textarea {
            min-height: 140px;
            resize: vertical;
            padding-top: 15px;
        }

        .input-box textarea + i {
            top: 20px;
            transform: none;
        }

        .input-box input:focus,
        .input-box select:focus,
        .input-box textarea:focus {
            border-color: #ff1e2d;
            box-shadow: 0 0 0 2px rgba(255, 30, 45, 0.08);
        }

        /* ==============================
           BUTTON
        ============================== */

        .send-btn {
            width: 100%;

            border: none;
            border-radius: 10px;

            padding: 15px;

            background: #ff1e2d;
            color: #fff;

            font-family: 'Poppins', sans-serif;
            font-size: 15px;
            font-weight: 600;

            cursor: pointer;

            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;

            transition: 0.3s ease;
        }

        .send-btn:hover {
            background: #d90012;
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(255, 30, 45, 0.2);
        }

        /* ==============================
           SUCCESS MESSAGE
        ============================== */

        .success-message {
            display: none;

            margin-top: 15px;
            padding: 12px 15px;

            background: rgba(0, 200, 100, 0.1);
            border: 1px solid rgba(0, 200, 100, 0.4);
            border-radius: 8px;

            color: #4cff9a;
            font-size: 13px;
            text-align: center;
        }

        /* ==============================
           MOBILE
        ============================== */

        @media (max-width: 900px) {

            .contact-section {
                padding: 50px 5%;
            }

            .contact-container {
                grid-template-columns: 1fr;
            }

            .contact-heading h1 {
                font-size: 43px;
            }
        }

        @media (max-width: 600px) {

            .contact-section {
                padding: 40px 18px;
            }

            .contact-heading {
                margin-bottom: 35px;
            }

            .small-title {
                font-size: 12px;
                letter-spacing: 4px;
            }

            .contact-heading h1 {
                font-size: 36px;
            }

            .contact-heading p {
                font-size: 14px;
            }

            .contact-card {
                padding: 25px 20px;
                border-radius: 14px;
            }

            .contact-card h2 {
                font-size: 23px;
            }

            .form-row {
                grid-template-columns: 1fr;
                gap: 0;
            }

            .info-item {
                gap: 15px;
            }

            .info-icon {
                min-width: 48px;
                width: 48px;
                height: 48px;
                font-size: 18px;
            }

            .info-content h3 {
                font-size: 14px;
            }

            .info-content p {
                font-size: 13px;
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
.payment-section {{
    padding-top: 10px !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: auto !important;
    height: auto !important;
}}

.payment-grid {{
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}}

.card-box:last-child {{
    margin-bottom: 0 !important;
}}

.footer {{
    margin-top: 10px !important;
}}
.payment-section {{
    padding-bottom: 10px;
    margin-bottom: 0;
}}

.payment-grid {{
    margin-bottom: 0;
}}

.card-box {{
    margin-bottom: 15px;
}}

body {{
    margin-bottom: 0;
}}
 </style>

  <body>
   <header class="moviex-header">
      <a href="movie.html" class="logo"> MOVIE<span>X</span> </a>

      <nav class="nav-menu">
        <a href="home_page.py"> Home </a>

        <a href="movie_page.py"> Movies </a>

     

        <a href="my_bookings.py"> My Bookings </a>

        <a href="contact.py" class="active"> Contact </a>
      </nav>

      

        <a href="profile.py" class="profile-icon">
          <i class="fa-solid fa-user"></i>
        </a>
      </div>
    </header>




    <!-- ==============================
         CONTACT SECTION
    ============================== -->

    <section class="contact-section">

        <!-- Heading -->
        <div class="contact-heading">

          
            <h1>
                Contact <span>Us</span>
            </h1>

            <div class="heading-line"></div>

            <p>
                Have a question, suggestion, or need help?
                We're here to help you.
                Feel free to reach out to us anytime.
            </p>

        </div>


        <!-- Main Container -->
        <div class="contact-container">


            <!-- ==============================
                 CONTACT INFORMATION
            ============================== -->

            <div class="contact-card">

                <h2>
                    Contact <span>Information</span>
                </h2>

                <p class="card-description">
                    You can reach us through the following channels.
                </p>


                <!-- Phone -->
                <div class="info-item">

                    <div class="info-icon">
                        <i class="fa-solid fa-phone"></i>
                    </div>

                    <div class="info-content">

                        <h3>
                            Phone Number
                        </h3>

                        <p>
                            +91 9597478053
                        </p>

                    </div>

                </div>


                <!-- Email -->
                <div class="info-item">

                    <div class="info-icon">
                        <i class="fa-solid fa-envelope"></i>
                    </div>

                    <div class="info-content">

                        <h3>
                            Email Address
                        </h3>

                        <p>
                            hariniharini5456@gmail.com
                        </p>

                    </div>

                </div>


                <!-- Support Hours -->
                <div class="info-item">

                    <div class="info-icon">
                        <i class="fa-solid fa-clock"></i>
                    </div>

                    <div class="info-content">

                        <h3>
                            Support Hours
                        </h3>

                        <p>
                            Available 24/7
                        </p>

                    </div>

                </div>


                <!-- General Support -->
                <div class="info-item">

                    <div class="info-icon">
                        <i class="fa-regular fa-comment"></i>
                    </div>

                    <div class="info-content">

                        <h3>
                            General Support
                        </h3>

                        <p>
                            For any queries or feedback
                        </p>

                    </div>

                </div>

            </div>


            <!-- ==============================
                 MESSAGE FORM
            ============================== -->

            <div class="contact-card">

                <h2>
                    Send Us a <span>Message</span>
                </h2>

                <p class="card-description">
                    Fill in the form below and we'll get back to you
                    as soon as possible.
                </p>


              <form id="contactForm" method="post" action="contact.py">


                    <!-- Name + Email -->
                    <div class="form-row">


                        <!-- Name -->
                        <div class="form-group">

                            <label>
                                Your Name
                            </label>

                            <div class="input-box">

                                <i class="fa-regular fa-user"></i>

                                <input
                                    type="text"
                                    name="name"
                                    placeholder="Enter your name"
                                    required
                                >

                            </div>

                        </div>


                        <!-- Email -->
                        <div class="form-group">

                            <label>
                                Your Email
                            </label>

                            <div class="input-box">

                                <i class="fa-regular fa-envelope"></i>

                                <input
                                    type="email"
                                    name="email"
                                    placeholder="Enter your email"
                                    required
                                >

                            </div>

                        </div>

                    </div>


                    <!-- Subject -->
                    <div class="form-group">

                        <label>
                            Subject
                        </label>

                        <div class="input-box">

                            <i class="fa-solid fa-tag"></i>

                            <select name="subject" required>

                                <option value="">
                                    Select a subject
                                </option>

                                <option value="Booking Help">
                                    Booking Help
                                </option>

                                <option value="Account Issue">
                                    Account Issue
                                </option>

                                <option value="Technical Issue">
                                    Technical Issue
                                </option>

                                <option value="Feedback">
                                    Feedback
                                </option>

                                <option value="Other">
                                    Other
                                </option>

                            </select>

                        </div>

                    </div>


                    <!-- Message -->
                    <div class="form-group">

                        <label>
                            Message
                        </label>

                        <div class="input-box">

                            <i class="fa-regular fa-message"></i>

                            <textarea
                                name="message"
                                placeholder="Write your message here..."
                                required
                            ></textarea>

                        </div>

                    </div>


                    <!-- Button -->
                    <button
                        type="submit"
                        class="send-btn"
                    >

                        <i class="fa-solid fa-paper-plane"></i>

                        Send Message

                    </button>


                    <!-- Success -->
                    <div
                        class="success-message"
                        id="successMessage"
                    >
                        Your message has been submitted successfully.
                    </div>

                </form>

            </div>

        </div>

    </section>
    
    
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


</body>
</html>

""")

name = form.getvalue("name")
email = form.getvalue("email")
subject = form.getvalue("subject")
message = form.getvalue("message")


if name and email and subject and message:

    # -----------------------------
    # SAVE MESSAGE INTO DATABASE
    # -----------------------------

    sql = """
    INSERT INTO contactt
    (name, email, subject, message)
    VALUES (%s, %s, %s, %s)
    """

    cur.execute(sql, (name, email, subject, message))
    con.commit()


    # -----------------------------
    # SEND EMAIL TO YOU
    # -----------------------------

    fromadd = "hariniharini5456@gmail.com"

    pwd ="vrbs orvi fmak whum"

    toadd = "hariniharini5456@gmail.com"

    email_subject = "MovieX Contact - " + subject

    body = f"""MovieX Contact Message

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}

------------------------------
This message was submitted from
the MovieX Contact Us page.
"""

    msg = f"Subject: {email_subject}\n\n{body}"


    # Gmail SMTP
    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.ehlo()

    server.starttls()

    server.login(fromadd, pwd)

    server.sendmail(
        fromadd,
        toadd,
        msg
    )

    server.quit()


    # -----------------------------
    # SUCCESS
    # -----------------------------

    print("""
    <script>
    alert("Your message has been sent successfully. We will get back to you soon.");
    window.location="contact.py";
    </script>
    """)


elif name is not None or email is not None or subject is not None or message is not None:

    print("""
    <script>
    alert("Please fill all the fields.");
    window.location="contact.py";
    </script>
    """)

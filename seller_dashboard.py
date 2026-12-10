#!C:/Users/ELCOT/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html\r\n\r\n""")
import cgi, cgitb, pymysql
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="theatre")
cur = con.cursor()
form = cgi.FieldStorage()

print("""


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MovieX | Seller Portal</title>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">

    <style>
        :root {
            --blue: #078cff;
            --blue-light: #12aaff;
            --background: #020a19;
            --muted: #c5d5f0;
            --border: rgba(0,132,255,.55);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: "Inter", sans-serif;
            color: white;
            background: var(--background);
            min-height: 100vh;
            overflow-x: hidden;
        }

        a {
            color: inherit;
            text-decoration: none;
        }

        button {
            font: inherit;
        }

        .navbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 18px 5%;
            background: rgba(0,7,21,.94);
            border-bottom: 1px solid rgba(0,132,255,.25);
        }

        .logo {
            font-size: 26px;
            font-weight: 800;
        }

        .logo span,
        .hero h1 span {
            color: var(--blue);
        }

        .nav-links {
            display: flex;
            gap: 25px;
        }

        .nav-links a {
            color: #d9e6ff;
            font-size: 13px;
        }

        .nav-links a:hover {
            color: var(--blue-light);
        }

        .container {
            width: min(1400px,92%);
            margin: auto;
        }

        .hero {
            padding: 48px 0 35px;
            text-align: center;
        }

        .hero h1 {
            font-size: clamp(44px,6vw,72px);
            font-weight: 800;
            letter-spacing: -2px;
        }

        .hero p {
            margin-top: 12px;
            color: #d4e0f8;
            line-height: 1.7;
        }

        .underline {
            width: 52px;
            height: 4px;
            margin: 22px auto 0;
            background: var(--blue);
            border-radius: 10px;
        }

        .seller-grid {
            display: grid;
            grid-template-columns: repeat(2,minmax(0,1fr));
            gap: 24px;
        }

        .seller-card {
            padding: 17px;
            background: linear-gradient(
                145deg,
                rgba(4,22,48,.97),
                rgba(2,12,29,.97)
            );
            border: 1px solid var(--border);
            border-radius: 21px;
            transition: .25s;
        }

        .seller-card:hover {
            transform: translateY(-4px);
            border-color: var(--blue-light);
            box-shadow: 0 12px 35px rgba(0,100,255,.12);
        }

        .card-image {
            width: 100%;
            height: 225px;
            display: block;
            object-fit: cover;
            border-radius: 13px;
        }

        .card-details {
            display: flex;
            align-items: center;
            gap: 18px;
            padding: 20px 5px;
        }

        .icon-box {
            width: 65px;
            height: 65px;
            flex-shrink: 0;
            display: grid;
            place-items: center;
            color: var(--blue);
            font-size: 28px;
            background: rgba(0,100,255,.13);
            border: 1px solid var(--blue);
            border-radius: 16px;
        }

        .card-details h2 {
            font-size: 23px;
            margin-bottom: 8px;
        }

        .card-details p {
            color: var(--muted);
            font-size: 13px;
            line-height: 1.7;
        }

        .primary-btn {
            width: 100%;
            display: inline-flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            padding: 16px 12px;
            color: white;
            font-weight: 700;
            font-size: 14px;
            background: linear-gradient(
                110deg,
                #14aaff,
                #087aff,
                #075cff
            );
            border: none;
            border-radius: 12px;
            cursor: pointer;
            transition: .25s;
        }

        .primary-btn i {
            margin-left: 5px;
        }

        .primary-btn:hover {
            filter: brightness(1.12);
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,100,255,.2);
        }

        /* FOOTER */

        .moviex-footer {
            margin-top: 40px;
            padding: 22px 5% 0;
            background: rgba(0,6,19,.98);
            border-top: 1px solid rgba(0,140,255,.4);
        }

        .admin-contact {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            flex-wrap: wrap;
            padding: 18px 10px;
            color: var(--muted);
            font-size: 12px;
            text-align: center;
        }

        .admin-contact > i {
            color: var(--blue-light);
            font-size: 16px;
        }

        .admin-contact strong {
            color: white;
        }

        .admin-contact a {
            color: var(--blue-light);
            font-weight: 600;
            overflow-wrap: anywhere;
        }

        .admin-contact a:hover {
            color: white;
            text-decoration: underline;
        }

        .contact-admin-btn {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 9px 13px;
            color: #8fd5ff;
            background: rgba(0,120,255,.1);
            border: 1px solid rgba(0,140,255,.45);
            border-radius: 9px;
            cursor: pointer;
            font-size: 12px;
            transition: .2s;
        }

        .contact-admin-btn:hover {
            background: rgba(0,120,255,.22);
        }

        /* CONTACT ADMIN POPUP */

        .popup-backdrop {
            position: fixed;
            inset: 0;
            z-index: 2000;
            display: none;
            align-items: center;
            justify-content: center;
            padding: 18px;
            background: rgba(0,4,16,.82);
            backdrop-filter: blur(9px);
            overflow-y: auto;
        }

        .popup-backdrop.open {
            display: flex;
        }

        .popup-card {
            position: relative;
            width: min(460px,100%);
            padding: 35px 27px;
            text-align: center;
            background: linear-gradient(145deg,#081d3b,#020b1b);
            border: 1px solid rgba(0,140,255,.75);
            border-radius: 22px;
            box-shadow: 0 0 45px rgba(0,100,255,.2);
            animation: popupAppear .22s ease;
        }

        @keyframes popupAppear {
            from {
                opacity: 0;
                transform: translateY(12px) scale(.98);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .popup-close {
            position: absolute;
            top: 12px;
            right: 15px;
            width: 35px;
            height: 35px;
            color: white;
            background: transparent;
            border: none;
            font-size: 26px;
            cursor: pointer;
        }

        .popup-icon {
            width: 70px;
            height: 70px;
            display: grid;
            place-items: center;
            margin: 0 auto 20px;
            color: var(--blue-light);
            font-size: 29px;
            background: rgba(0,120,255,.13);
            border: 1px solid var(--blue);
            border-radius: 20px;
        }

        .popup-card h2 {
            font-size: 25px;
            margin-bottom: 12px;
        }

        .popup-card h2 span {
            color: var(--blue-light);
        }

        .popup-card p {
            color: var(--muted);
            font-size: 13px;
            line-height: 1.8;
            margin-bottom: 20px;
        }

        .email-box {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            padding: 14px 10px;
            margin-bottom: 18px;
            background: rgba(0,100,255,.08);
            border: 1px solid rgba(0,132,255,.35);
            border-radius: 12px;
            color: #8fd5ff;
            font-size: 13px;
            overflow-wrap: anywhere;
        }

        .email-button {
            width: 100%;
            display: inline-flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            padding: 14px;
            color: white;
            background: linear-gradient(110deg,#12aaff,#075cff);
            border-radius: 12px;
            font-weight: 700;
            font-size: 14px;
            transition: .2s;
        }

        .email-button:hover {
            filter: brightness(1.12);
        }

        .popup-note {
            margin-top: 16px;
            color: #8fa6c8;
            font-size: 11px;
        }

        @media (max-width: 900px) {
            .seller-grid {
                grid-template-columns: 1fr;
            }

            .nav-links {
                gap: 12px;
            }
        }

        @media (max-width: 600px) {
            .navbar {
                padding: 17px 5%;
            }

            .logo {
                font-size: 23px;
            }

            .nav-links {
                display: none;
            }

            .hero {
                padding: 35px 0 28px;
            }

            .hero h1 {
                letter-spacing: -1px;
            }

            .card-image {
                height: 180px;
            }

            .card-details {
                gap: 12px;
            }

            .icon-box {
                width: 55px;
                height: 55px;
                font-size: 23px;
            }

            .card-details h2 {
                font-size: 20px;
            }

            .popup-card {
                padding: 32px 18px 24px;
            }

            .email-box {
                font-size: 11px;
            }

            .admin-contact {
                line-height: 1.9;
            }
        }
    </style>
</head>

<body>

    <!-- NAVIGATION -->

    
    <!-- MAIN CONTENT -->

    <main class="container" id="home">

        <section class="hero">
            <h1>MOVIE<span>X</span></h1>
            <p>Partner with MovieX and reach movie lovers.</p>
            <div class="underline"></div>
        </section>

        <section class="seller-grid">

            <!-- MOVIE SELLER CARD -->

            <article class="seller-card" id="movieSeller">

                <img
                    class="card-image"
                    src="https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1200&q=85"
                    alt="Movie cinema">

                <div class="card-details">
                    <div class="icon-box">
                        <i class="fa-solid fa-film"></i>
                    </div>

                    <div>
                        <h2>Movie Seller</h2>
                        <p>
                            Register as a movie distributor and
                            manage your movies.
                        </p>
                    </div>
                </div>

                <button
                    class="primary-btn"
                    type="button"
                    onclick="goToMovieRegistration()">

                    Register as Movie Seller
                    <i class="fa-solid fa-arrow-right"></i>
                </button>

            </article>

            <!-- THEATRE SELLER CARD -->

            <article class="seller-card" id="theatreSeller">

                <img
                    class="card-image"
                    src="https://images.unsplash.com/photo-1517604931442-7e0c8ed2963c?auto=format&fit=crop&w=1200&q=85"
                    alt="Theatre auditorium">

                <div class="card-details">
                    <div class="icon-box">
                        <i class="fa-solid fa-building"></i>
                    </div>

                    <div>
                        <h2>Theatre Seller</h2>
                        <p>
                            Register your theatre and manage
                            your theatre details.
                        </p>
                    </div>
                </div>

                <button
                    class="primary-btn"
                    type="button"
                    onclick="goToTheatreRegistration()">

                    Register as Theatre Seller
                    <i class="fa-solid fa-arrow-right"></i>
                </button>

            </article>

        </section>
    </main>

    <!-- FOOTER -->

    <footer class="moviex-footer" id="contact">

        <div class="admin-contact">

            <i class="fa-solid fa-envelope"></i>

            <strong>Admin Support:</strong>

            <a href="mailto:hariniharini5456@gmail.com">
                hariniharini5456@gmail.com
            </a>

            <button
                class="contact-admin-btn"
                type="button"
                onclick="openAdminPopup()">

                <i class="fa-solid fa-paper-plane"></i>
                Contact Admin
            </button>

        </div>
    </footer>

    <!-- CONTACT ADMIN POPUP ONLY -->

    <div
        class="popup-backdrop"
        id="adminPopup"
        role="dialog"
        aria-modal="true"
        aria-labelledby="adminPopupTitle">

        <div class="popup-card">

            <button
                class="popup-close"
                type="button"
                onclick="closeAdminPopup()"
                aria-label="Close popup">

                &times;
            </button>

            <div class="popup-icon">
                <i class="fa-solid fa-headset"></i>
            </div>

            <h2 id="adminPopupTitle">
                Contact <span>Admin</span>
            </h2>

            <p>
                Need help with seller registration, account approval,
                or login issues? Contact the MovieX administrator.
            </p>

            <div class="email-box">
                <i class="fa-solid fa-envelope"></i>
                <span>hariniharini5456@gmail.com</span>
            </div>

            <a
                class="email-button"
                href="mailto:hariniharini5456@gmail.com?subject=MovieX%20Seller%20Support">

                <i class="fa-solid fa-paper-plane"></i>
                Send Email
            </a>

            <p class="popup-note">
                Your default email application will open.
            </p>

        </div>
    </div>

    <script>
        const adminPopup = document.getElementById("adminPopup");

        // Open the separate Movie Seller registration CGI page.
        function goToMovieRegistration() {
            window.location.href = "sellermovie_reg.py";
        }

        // Open the separate Theatre Seller registration CGI page.
        function goToTheatreRegistration() {
            window.location.href = "addtheatre_reg.py";
        }

        // Open Contact Admin popup.
        function openAdminPopup() {
            adminPopup.classList.add("open");
            document.body.style.overflow = "hidden";
        }

        // Close Contact Admin popup.
        function closeAdminPopup() {
            adminPopup.classList.remove("open");
            document.body.style.overflow = "";
        }

        // Close popup when clicking outside the popup card.
        adminPopup.addEventListener("click", function(event) {
            if (event.target === adminPopup) {
                closeAdminPopup();
            }
        });

        // Close popup with Escape key.
        document.addEventListener("keydown", function(event) {
            if (event.key === "Escape") {
                closeAdminPopup();
            }
        });
    </script>

</body>
</html>
```
      """)
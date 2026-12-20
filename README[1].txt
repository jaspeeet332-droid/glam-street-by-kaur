GLAM STREET BY KAUR WEBSITE

Included:
- Responsive storefront with supplied logo and 58 supplied product photos.
- Product prices: Rose Bouquet ₹499, Chocolate Hamper ₹799, Birthday Hamper ₹999, Customized Gift Box starting ₹599.
- Instagram ordering link: https://www.instagram.com/glamstreet.by_kaur/
- Flask admin backend to add, edit, delete products and upload product photos.

RUN LOCALLY (Windows):
1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open Command Prompt in the extracted glamstreet_website folder.
4. Run: py -m venv venv
5. Run: venv\Scripts\activate
6. Run: pip install -r requirements.txt
7. Run: py app.py
8. Open http://127.0.0.1:5000

ADMIN:
Open http://127.0.0.1:5000/admin
Default demo password: glamadmin123
Change it before publishing by setting environment variable ADMIN_PASSWORD to a strong password.
Also set SECRET_KEY to a long random secret before deployment.

LIVE PUBLISHING:
This package is ready to deploy to a Python/Flask hosting provider, but it is NOT live yet. A hosting account/domain and deployment configuration are still needed. Instagram DM is the order channel; this starter does not process online payments or collect orders in a database.

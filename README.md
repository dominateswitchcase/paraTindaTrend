ParaTinda: Store Management System
ParaTinda is a streamlined web-based store management system built to help small business owners track their inventory. This project utilizes a Flask REST API, a Vue.js frontend, and an Oracle relational database.
Developed by Group: r u DTF?
Rowen Dominic S.J. Casaul (Back End)
Krisselle Mae Era (Front End)
Francis John Paul S. Daluro (Database)

🛠 Midterm Features (Current Prototype)
Authentication Module: A secure system for user Registration and Login. It validates credentials against the database to grant access to the management dashboard.
Product Entry (Create): A dedicated interface to add new items to the inventory. Supports adding specific details such as product name, price, and category directly to the relational database.

🚀 Recommended IDE Setup
VS Code + Vue (Official) (and disable Vetur).

⚙️ Project Setup
Backend (Flask API)
Requirements:
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-CORS==4.0.0
python-oracledb==1.3.1
Werkzeug==2.3.7
Installation & Execution:
Navigate to the backend directory.
Install dependencies:
Bash
pip install Flask==2.3.3 Flask-SQLAlchemy==3.0.5 Flask-CORS==4.0.0 python-oracledb==1.3.1 Werkzeug==2.3.7


Run the Flask server:
Bash
python app.py


Frontend (Vue.js UI)
Installation & Execution:
Navigate into the UI directory:
Bash
cd paratinda-ui
cd paratinda-ui
npm run dev
Install Node packages:
Bash
npm install


Start the development server:
Bash
npm run dev


Open the local host link provided in your terminal to view the application.

📂 Project Structure
backend/: Flask API, database models, and Oracle connection logic.
paratinda-ui/: Vue.js components, views, and assets.
.gitignore: Configured to exclude node_modules, __pycache__, and environment variables.


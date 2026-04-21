# ParaTinda: Store Management System

ParaTinda is a streamlined web-based store management system built to help small business owners track their inventory. This project utilizes a Flask REST API, a Vue.js frontend, and an Oracle relational database.

**Developed by Group: r u DTF?**
* **Rowen Dominic S.J. Casaul** (Back End)
* **Krisselle Mae Era** (Front End)
* **Francis John Paul S. Daluro** (Database)

---

## 🛠 Midterm Features (Current Prototype)

* **Authentication Module:** A secure system for user Registration and Login. It validates credentials against the database to grant access to the management dashboard.
* **Product Entry (Create):** A dedicated interface to add new items to the inventory. Supports adding specific details such as product name, price, and category directly to the relational database.

---

## 🚀 Recommended IDE Setup

* **VS Code** + **Vue (Official)** extension (ensure **Vetur** is disabled).

---

## ⚙️ Project Setup

### Backend (Flask API)

**Requirements:**
`Flask==2.3.3`, `Flask-SQLAlchemy==3.0.5`, `Flask-CORS==4.0.0`, `python-oracledb==1.3.1`, `Werkzeug==2.3.7`

**Installation & Execution:**
1. Navigate to the backend directory.
2. Install dependencies:
   ```bash
   pip install Flask==2.3.3 Flask-SQLAlchemy==3.0.5 Flask-CORS==4.0.0 python-oracledb==1.3.1 Werkzeug==2.3.7

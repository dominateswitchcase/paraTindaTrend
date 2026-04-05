from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import oracledb

app = Flask(__name__)
CORS(app)

# ============================
# ORACLE CONNECTION (FIXED)
# ============================

# Use correct Oracle SQLAlchemy format
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'oracle+oracledb://system:dominiccasaul12345@localhost:1521/?service_name=xe'
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


def get_json():
    data = request.get_json(silent=True)
    if data is None:
        return None, jsonify({"message": "Invalid JSON"}), 400
    return data, None, None
# ============================
# MODELS
# ============================

class User(db.Model):
    __tablename__ = 'USERS'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=True)  
    password_hash = db.Column(db.String(255), nullable=False)

class Product(db.Model):
    __tablename__ = 'PRODUCTS'

    prod_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock_qty = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(20), nullable=False)

    # Dynamic fields
    expiration_date = db.Column(db.Date)
    warranty_months = db.Column(db.Integer)


def get_db_connection():
    return oracledb.connect(
        user="system",
        password="dominiccasaul12345",
        dsn="localhost:1521/xe"
    )


# ============================
# AUTH ROUTES
# ============================
@app.route('/api/auth/register', methods=['POST'])
def register():
    data, err, code = get_json()
    if err:
        return err, code

    username = data.get('username')
    password = data.get('password')
    email = data.get('email')  # Optional now

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    try:
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({"message": "Username already exists"}), 409

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,  # Can be None
            password_hash=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return jsonify({"message": "Registration Successful"}), 201

    except Exception as e:
        print("REGISTER ERROR:", e)
        return jsonify({"message": "Server error during registration"}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json

    user = User.query.filter_by(username=data.get('username')).first()

    if user and check_password_hash(user.password_hash, data.get('password')):
        return jsonify({"message": "Login Successful"}), 200

    return jsonify({"message": "Invalid Login"}), 401


# ============================
# PRODUCT CREATE
# ============================
@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.json
    try:
        # Use the SID 'xe' connection we discussed
        conn = get_db_connection() 
        cursor = conn.cursor()
        
        # SQL for Oracle XE
        sql = """INSERT INTO PRODUCTS (NAME, PRICE, STOCK_QTY, CATEGORY, DETAIL_VALUE) 
                 VALUES (:1, :2, :3, :4, :5)"""
        
        cursor.execute(sql, [
            data['name'], 
            data['price'], 
            data['stock'], 
            data['category'], 
            data['detail_value']
        ])
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"message": "Successfully saved to Oracle XE!"}), 201
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500
# ============================
# TEST ROUTE (VERY IMPORTANT)
# ============================

@app.route('/')
def home():
    return "ParaTinda API is running..."


# ============================
# RUN APP
# ============================

if __name__ == '__main__':
    app.run(port=5000, debug=True)
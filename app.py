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

# ============================
# MODELS
# ============================

class User(db.Model):
    __tablename__ = 'USERS'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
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


# ============================
# AUTH ROUTES
# ============================

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json

    if not data.get('username') or not data.get('password'):
        return jsonify({"message": "All fields required"}), 400

    # Check if user exists
    existing_user = User.query.filter_by(username=data['username']).first()
    if existing_user:
        return jsonify({"message": "Username already exists"}), 409

    hashed_password = generate_password_hash(data['password'])

    new_user = User(
        username=data['username'],
        password_hash=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Registration Successful"}), 201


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
        product = Product(
            name=data['name'],
            price=data['price'],
            stock_qty=data['stock_qty'],  # FIXED
            category=data['category'],
            expiration_date=data.get('expiration_date'),
            warranty_months=data.get('warranty_months')
        )

        db.session.add(product)
        db.session.commit()

        return jsonify({"message": "Product Added Successfully"}), 201

    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 500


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
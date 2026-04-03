from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import oracledb
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Oracle DB Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'oracle+oracledb://username:password@localhost:1521/?service_name=XE'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ========================
# MODELS
# ========================

class User(db.Model):
    __tablename__ = 'USERS'
    USER_ID = db.Column(db.Integer, primary_key=True)
    USERNAME = db.Column(db.String(50), unique=True, nullable=False)
    EMAIL = db.Column(db.String(100), unique=True, nullable=False)
    PASSWORD_HASH = db.Column(db.String(255), nullable=False)


class Product(db.Model):
    __tablename__ = 'PRODUCTS'
    PROD_ID = db.Column(db.Integer, primary_key=True)
    NAME = db.Column(db.String(100), nullable=False)
    PRICE = db.Column(db.Float, nullable=False)
    STOCK_QTY = db.Column(db.Integer, default=0)
    CATEGORY = db.Column(db.String(20), nullable=False)
    EXPIRATION_DATE = db.Column(db.Date)
    WARRANTY_MONTHS = db.Column(db.Integer)


# ========================
# AUTH ROUTES
# ========================

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json

    hashed_password = generate_password_hash(data['password'])

    user = User(
        USERNAME=data['username'],
        EMAIL=data['email'],
        PASSWORD_HASH=hashed_password
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Registration Successful"}), 201


@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json

    user = User.query.filter_by(USERNAME=data['username']).first()

    if user and check_password_hash(user.PASSWORD_HASH, data['password']):
        return jsonify({"message": "Login Successful"}), 200

    return jsonify({"message": "Invalid Login"}), 401


# ========================
# PRODUCT CREATE (CRUD)
# ========================

@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.json

    product = Product(
        NAME=data['name'],
        PRICE=data['price'],
        STOCK_QTY=data['stock_qty'],
        CATEGORY=data['category'],
        EXPIRATION_DATE=data.get('expiration_date'),
        WARRANTY_MONTHS=data.get('warranty_months')
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product Added Successfully"}), 201


if __name__ == '__main__':
    app.run(debug=True)
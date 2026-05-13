from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import oracledb
import os

app = Flask(__name__)
CORS(app)

# ============================
# ORACLE CONNECTION (FIXED)
# ============================

# Use environment variables for runtime configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    'DATABASE_URL',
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
        user=os.environ.get('ORACLE_USER', 'system'),
        password=os.environ.get('ORACLE_PASSWORD', 'dominiccasaul12345'),
        dsn=os.environ.get('ORACLE_DSN', 'localhost:1521/xe')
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
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"message": "Invalid or missing JSON payload."}), 400

    name = data.get('name')
    category = data.get('category')
    detail_value = data.get('detail_value')

    if not name or not category or detail_value is None:
        return jsonify({"message": "Name, category, and detail value are required."}), 400

    try:
        price = float(data.get('price', 0))
        stock = int(data.get('stock', 0))
    except (TypeError, ValueError):
        return jsonify({"message": "Price must be numeric and stock must be an integer."}), 400

    if price <= 0 or stock < 0:
        return jsonify({"message": "Price must be greater than 0 and stock cannot be negative."}), 400

    if category not in ['GROCERY', 'GENERAL']:
        return jsonify({"message": "Category must be either GROCERY or GENERAL."}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = """INSERT INTO PRODUCTS (NAME, PRICE, STOCK_QTY, CATEGORY, DETAIL_VALUE) 
                 VALUES (:1, :2, :3, :4, :5)"""
        cursor.execute(sql, [
            name,
            price,
            stock,
            category,
            str(detail_value)
        ])
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Successfully saved to Oracle XE!"}), 201
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


@app.route('/api/products', methods=['GET'])
def list_products():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT PROD_ID, NAME, PRICE, STOCK_QTY, CATEGORY, DETAIL_VALUE FROM PRODUCTS ORDER BY NAME"
        )
        rows = [
            {
                'prod_id': int(r[0]),
                'name': r[1],
                'price': float(r[2]) if r[2] is not None else None,
                'stock_qty': int(r[3]) if r[3] is not None else 0,
                'category': r[4],
                'detail_value': r[5]
            }
            for r in cursor.fetchall()
        ]
        cursor.close()
        conn.close()
        return jsonify({'products': rows}), 200
    except Exception as e:
        print(f"Error listing products: {e}")
        return jsonify({"message": "Database Error: could not retrieve products."}), 500




# ============================
# PRODUCT UPDATE & DELETE
# ============================
@app.route('/api/products/<int:prod_id>', methods=['PUT'])
def update_product(prod_id):
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"message": "Invalid or missing JSON payload."}), 400

    name = data.get('name')
    price = data.get('price')
    stock = data.get('stock')
    category = data.get('category')
    detail_value = data.get('detail_value')

    try:
        if price is not None:
            price = float(price)
        if stock is not None:
            stock = int(stock)
    except (TypeError, ValueError):
        return jsonify({"message": "Price must be numeric and stock must be an integer."}), 400

    if price is not None and price <= 0:
        return jsonify({"message": "Price must be greater than 0."}), 400

    if stock is not None and stock < 0:
        return jsonify({"message": "Stock cannot be negative."}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        updates = []
        params = []
        
        if name:
            updates.append("NAME = :1")
            params.append(name)
        if price is not None:
            updates.append(f"PRICE = :{len(params) + 1}")
            params.append(price)
        if stock is not None:
            updates.append(f"STOCK_QTY = :{len(params) + 1}")
            params.append(stock)
        if detail_value:
            updates.append(f"DETAIL_VALUE = :{len(params) + 1}")
            params.append(str(detail_value))
        
        if not updates:
            return jsonify({"message": "No fields to update."}), 400
        
        params.append(prod_id)
        sql = f"UPDATE PRODUCTS SET {', '.join(updates)} WHERE PROD_ID = :{len(params)}"
        cursor.execute(sql, params)
        conn.commit()
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({"message": "Product not found."}), 404
        
        cursor.close()
        conn.close()
        return jsonify({"message": "Product updated successfully."}), 200
    except Exception as e:
        print(f"Error updating product: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


@app.route('/api/products/<int:prod_id>', methods=['DELETE'])
def delete_product(prod_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM PRODUCTS WHERE PROD_ID = :1", [prod_id])
        conn.commit()
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({"message": "Product not found."}), 404
        
        cursor.close()
        conn.close()
        return jsonify({"message": "Product deleted successfully."}), 200
    except Exception as e:
        print(f"Error deleting product: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


# ============================
# TRANSACTIONS
# ============================
@app.route('/api/transactions', methods=['POST'])
def create_transaction():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"message": "Invalid or missing JSON payload."}), 400

    items = data.get('items', [])
    payment_method = data.get('payment_method', 'CASH')
    amount_paid = data.get('amount_paid', 0)
    total_amount = data.get('total_amount', 0)
    tax_amount = data.get('tax_amount', 0)

    if not items or len(items) == 0:
        return jsonify({"message": "Transaction must contain at least one item."}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Create transaction record (you may need to create TRANSACTIONS and TRANSACTION_ITEMS tables)
        # For now, we'll just update stock quantities for each product
        
        for item in items:
            prod_id = item.get('prod_id')
            quantity = item.get('quantity', 0)
            
            if not prod_id or quantity <= 0:
                continue
            
            # Deduct from stock
            cursor.execute(
                "UPDATE PRODUCTS SET STOCK_QTY = STOCK_QTY - :1 WHERE PROD_ID = :2",
                [quantity, prod_id]
            )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"message": "Transaction completed successfully."}), 201
    except Exception as e:
        print(f"Error creating transaction: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    try:
        # This endpoint returns mock data since we haven't created transaction tables yet
        # In production, query actual TRANSACTIONS table
        transactions = [
            {
                "id": 1001,
                "date": "2026-05-13T10:45:00",
                "items": [],
                "subtotal": 0,
                "tax_amount": 0,
                "total_amount": 0,
                "payment_method": "CASH",
                "amount_paid": 0
            }
        ]
        return jsonify({"transactions": transactions}), 200
    except Exception as e:
        print(f"Error retrieving transactions: {e}")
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
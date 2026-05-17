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
    picture = db.Column(db.Text)

    # Dynamic fields
    expiration_date = db.Column(db.Date)
    warranty_months = db.Column(db.Integer)


class Transaction(db.Model):
    __tablename__ = 'TRANSACTIONS'

    transaction_id = db.Column(db.Integer, primary_key=True)
    transaction_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    total_amount = db.Column(db.Float, nullable=False)
    tax_amount = db.Column(db.Float, default=0)
    payment_method = db.Column(db.String(20), default='CASH')
    amount_paid = db.Column(db.Float, nullable=False)

    # Relationship to items
    items = db.relationship('TransactionItem', backref='transaction', lazy=True)


class TransactionItem(db.Model):
    __tablename__ = 'TRANSACTION_ITEMS'

    item_id = db.Column(db.Integer, primary_key=True)
    transaction_id = db.Column(db.Integer, db.ForeignKey('TRANSACTIONS.transaction_id'), nullable=False)
    prod_id = db.Column(db.Integer, db.ForeignKey('PRODUCTS.prod_id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)

    # Relationship to product
    product = db.relationship('Product', backref='transaction_items')


def get_db_connection():
    return oracledb.connect(
        user=os.environ.get('ORACLE_USER', 'system'),
        password=os.environ.get('ORACLE_PASSWORD', 'dominiccasaul12345'),
        dsn=os.environ.get('ORACLE_DSN', 'localhost:1521/xe')
    )


def picture_column_exists(cursor):
    cursor.execute(
        "SELECT COUNT(*) FROM USER_TAB_COLUMNS WHERE TABLE_NAME = 'PRODUCTS' AND COLUMN_NAME = 'PICTURE'"
    )
    return int(cursor.fetchone()[0]) > 0


def ensure_picture_column(cursor):
    if not picture_column_exists(cursor):
        cursor.execute("ALTER TABLE PRODUCTS ADD PICTURE CLOB")
        return True
    return False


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
    email = data.get('email', f'{username}@paratinda.local')  # Generate default email

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    try:
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({"message": "Username already exists"}), 409

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,  # Auto-generate if not provided
            password_hash=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return jsonify({"message": "Registration Successful"}), 201

    except Exception as e:
        db.session.rollback()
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

    picture = data.get('picture')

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
        if not picture_column_exists(cursor):
            ensure_picture_column(cursor)

        sql = """INSERT INTO PRODUCTS (NAME, PRICE, STOCK_QTY, CATEGORY, DETAIL_VALUE, PICTURE) 
                 VALUES (:1, :2, :3, :4, :5, :6)"""
        picture_value = picture if picture else None
        
        # Set input sizes for CLOB column to handle large base64 strings
        cursor.setinputsizes(None, None, None, None, None, oracledb.DB_TYPE_CLOB)
        
        cursor.execute(sql, [
            name,
            price,
            stock,
            category,
            str(detail_value),
            picture_value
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
        if not picture_column_exists(cursor):
            ensure_picture_column(cursor)

        cursor.execute(
            "SELECT PROD_ID, NAME, PRICE, STOCK_QTY, CATEGORY, DETAIL_VALUE, PICTURE FROM PRODUCTS ORDER BY NAME"
        )
        rows = []
        for r in cursor.fetchall():
            # Read CLOB picture value properly
            picture = r[6]
            if picture is not None:
                try:
                    picture = picture.read()  # ← this is the key fix for Oracle CLOB
                except AttributeError:
                    picture = str(picture)    # already a string, use as-is

            rows.append({
                'prod_id': int(r[0]),
                'name': r[1],
                'price': float(r[2]) if r[2] is not None else None,
                'stock_qty': int(r[3]) if r[3] is not None else 0,
                'category': r[4],
                'detail_value': r[5],
                'picture': picture
            })

        cursor.close()
        conn.close()
        return jsonify({'products': rows}), 200
    except Exception as e:
        print(f"Error listing products: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500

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
    picture = data.get('picture')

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
        if picture is not None:
            updates.append(f"PICTURE = :{len(params) + 1}")
            params.append(picture)
        
        if not updates:
            return jsonify({"message": "No fields to update."}), 400
        
        params.append(prod_id)
        sql = f"UPDATE PRODUCTS SET {', '.join(updates)} WHERE PROD_ID = :{len(params)}"
        
        # Set input sizes for CLOB column if picture is being updated
        if picture is not None:
            input_sizes = [None] * len(params)
            # Find the position of the picture parameter and set it to DB_TYPE_CLOB
            picture_index = len([u for u in updates if 'PICTURE' not in u])
            input_sizes[picture_index] = oracledb.DB_TYPE_CLOB
            cursor.setinputsizes(*input_sizes)
        
        try:
            cursor.execute(sql, params)
        except Exception as update_err:
            if picture is not None and 'invalid identifier' in str(update_err).lower() and 'picture' in str(update_err).lower():
                # Retry without picture if DB schema is not migrated yet
                no_picture_updates = [u for u in updates if 'PICTURE' not in u]
                no_picture_params = [p for u, p in zip(updates, params[:-1]) if 'PICTURE' not in u]
                no_picture_params.append(prod_id)
                sql = f"UPDATE PRODUCTS SET {', '.join(no_picture_updates)} WHERE PROD_ID = :{len(no_picture_params)}"
                cursor.execute(sql, no_picture_params)
            else:
                raise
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


@app.route('/api/dashboard', methods=['GET'])
def get_dashboard_data():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get total stock
        cursor.execute("SELECT SUM(STOCK_QTY) FROM PRODUCTS")
        total_stock = cursor.fetchone()[0] or 0
        
        # Get total revenue (sum of all transaction totals)
        cursor.execute("SELECT SUM(TOTAL_AMOUNT) FROM TRANSACTIONS")
        total_revenue = cursor.fetchone()[0] or 0
        
        # Get inventory value (sum of price * stock for all products)
        cursor.execute("SELECT SUM(PRICE * STOCK_QTY) FROM PRODUCTS")
        inventory_value = cursor.fetchone()[0] or 0
        
        # Calculate expected tax (12% VAT on inventory value)
        expected_tax = inventory_value * 0.12
        
        # Get stock by category
        cursor.execute("""
            SELECT CATEGORY, SUM(STOCK_QTY) 
            FROM PRODUCTS 
            GROUP BY CATEGORY
        """)
        category_stocks = dict(cursor.fetchall())
        grocery_stock = category_stocks.get('GROCERY', 0)
        general_stock = category_stocks.get('GENERAL', 0)
        
        # Get low stock items (stock <= 5)
        cursor.execute("""
            SELECT COUNT(*) FROM PRODUCTS WHERE STOCK_QTY <= 5 AND STOCK_QTY > 0
        """)
        low_stock_count = cursor.fetchone()[0]
        
        # Get near expiry items (for grocery, if detail_value is date within 30 days)
        # This is simplified - assuming detail_value for grocery is date string
        cursor.execute("""
            SELECT COUNT(*) FROM PRODUCTS 
            WHERE CATEGORY = 'GROCERY' 
            AND TO_DATE(DETAIL_VALUE, 'YYYY-MM-DD') <= SYSDATE + 30
        """)
        near_expiry_count = cursor.fetchone()[0]
        
        cursor.close()
        conn.close()
        
        return jsonify({
            "total_stock": int(total_stock),
            "total_revenue": float(total_revenue),
            "inventory_value": float(inventory_value),
            "expected_tax": float(expected_tax),
            "grocery_stock": int(grocery_stock),
            "general_stock": int(general_stock),
            "low_stock_count": int(low_stock_count),
            "near_expiry_count": int(near_expiry_count)
        }), 200
    except Exception as e:
        print(f"Error retrieving dashboard data: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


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
        
        # Insert transaction
        transaction_id_var = cursor.var(int)
        cursor.execute("""
            INSERT INTO TRANSACTIONS (TOTAL_AMOUNT, TAX_AMOUNT, PAYMENT_METHOD, AMOUNT_PAID)
            VALUES (:1, :2, :3, :4)
            RETURNING TRANSACTION_ID INTO :5
        """, [total_amount, tax_amount, payment_method, amount_paid, transaction_id_var])
        transaction_id = int(transaction_id_var.getvalue()[0])
        
        # Insert transaction items and update stock
        for item in items:
            prod_id = item.get('prod_id')
            quantity = item.get('quantity', 0)
            unit_price = item.get('unit_price', 0)
            subtotal = item.get('subtotal', 0)
            
            if not prod_id or quantity <= 0:
                continue
            
            # Validate product exists
            cursor.execute("SELECT 1 FROM PRODUCTS WHERE PROD_ID = :1", [prod_id])
            if cursor.fetchone() is None:
                conn.rollback()
                cursor.close()
                conn.close()
                return jsonify({"message": f"Product with id {prod_id} does not exist."}), 400
            
            # Insert item
            cursor.execute("""
                INSERT INTO TRANSACTION_ITEMS (TRANSACTION_ID, PROD_ID, QUANTITY, UNIT_PRICE, SUBTOTAL)
                VALUES (:1, :2, :3, :4, :5)
            """, [transaction_id, prod_id, quantity, unit_price, subtotal])
            
            # Deduct from stock
            cursor.execute(
                "UPDATE PRODUCTS SET STOCK_QTY = STOCK_QTY - :1 WHERE PROD_ID = :2",
                [quantity, prod_id]
            )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"message": "Transaction completed successfully.", "transaction_id": transaction_id}), 201
    except Exception as e:
        print(f"Error creating transaction: {e}")
        return jsonify({"message": f"Database Error: {str(e)}"}), 500


@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get transactions with items
        cursor.execute("""
            SELECT 
                t.TRANSACTION_ID,
                t.TRANSACTION_DATE,
                t.TOTAL_AMOUNT,
                t.TAX_AMOUNT,
                t.PAYMENT_METHOD,
                t.AMOUNT_PAID,
                ti.ITEM_ID,
                ti.PROD_ID,
                p.NAME as PRODUCT_NAME,
                ti.QUANTITY,
                ti.UNIT_PRICE,
                ti.SUBTOTAL
            FROM TRANSACTIONS t
            LEFT JOIN TRANSACTION_ITEMS ti ON t.TRANSACTION_ID = ti.TRANSACTION_ID
            LEFT JOIN PRODUCTS p ON ti.PROD_ID = p.PROD_ID
            ORDER BY t.TRANSACTION_DATE DESC
        """)
        
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        # Group by transaction
        transactions_dict = {}
        for row in rows:
            tx_id = row[0]
            if tx_id not in transactions_dict:
                transactions_dict[tx_id] = {
                    "id": tx_id,
                    "date": row[1].isoformat() if row[1] else None,
                    "total_amount": float(row[2]),
                    "tax_amount": float(row[3]),
                    "payment_method": row[4],
                    "amount_paid": float(row[5]),
                    "items": []
                }
            
            if row[6]:  # item_id exists
                transactions_dict[tx_id]["items"].append({
                    "item_id": row[6],
                    "prod_id": row[7],
                    "product_name": row[8],
                    "quantity": int(row[9]),
                    "unit_price": float(row[10]),
                    "subtotal": float(row[11])
                })
        
        transactions = list(transactions_dict.values())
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
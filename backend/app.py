import pyodbc
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# Database Connection Function
def get_db_connection():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=LAPTOP-CETR6Q06\\SQLEXPRESS;"
            "DATABASE=epdms1;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"  # Fix SSL Error
        )
        return conn
    except Exception as e:
        print("Database Connection Error:", e)
        return None

# Logout Route
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('employee_login'))

# Employee Login
@app.route('/employee_login', methods=['GET', 'POST'])
def employee_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        if not conn:
            return "Database connection failed. Please try again later."

        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Employees WHERE username = ? AND password = ?", (username, password))
            employee = cursor.fetchone()

        conn.close()

        if employee:
            session['username'] = username  
            session['role'] = employee[2]  # Assuming role is the 3rd column
            return redirect(url_for('employee_dashboard'))  
        else:
            return render_template('employee_login.html', error="Invalid Username or Password")

    return render_template('employee_login.html')

# Employee Dashboard
# Employee Dashboard
@app.route('/employee_dashboard')
def employee_dashboard():
    if 'username' not in session:
        return redirect(url_for('employee_login'))

    conn = get_db_connection()
    if not conn:
        return "Database Connection Error"

    with conn.cursor() as cursor:
        # Fetch all products
        cursor.execute("SELECT product_id, name, category, price, stock FROM Products ORDER BY product_id ASC")
        products = cursor.fetchall()

        # Fetch recent orders (last 5 orders)
        cursor.execute("""
            SELECT TOP 5 o.order_id, c.name AS customer_name, p.name AS product_name, 
                   o.quantity, o.total_price, o.payment_mode, o.order_date
            FROM Orders o
            JOIN Customers c ON o.customer_id = c.customer_id
            JOIN Products p ON o.product_id = p.product_id
            ORDER BY o.order_date DESC
        """)
        recent_orders = cursor.fetchall()

        # Fetch employee count
        cursor.execute("SELECT COUNT(*) FROM Employees")
        employee_count = cursor.fetchone()[0]

    conn.close()

    return render_template('employee_dashboard.html', 
                           username=session['username'], 
                           products=products, 
                           recent_orders=recent_orders, 
                           employee_count=employee_count)

# Manage Products
@app.route('/manage_products', methods=['GET', 'POST'])
def manage_products():
    if 'username' not in session:
        return redirect(url_for('employee_login'))

    conn = get_db_connection()
    if not conn:
        return "Database Connection Error"

    with conn.cursor() as cursor:
        if request.method == 'POST':
            action = request.form.get('action')

            if action == "add":
                name = request.form['name']
                category = request.form['category']
                price = request.form['price']
                stock = request.form['stock']
                description = request.form['description']
                cursor.execute("INSERT INTO Products (name, category, price, stock, description) VALUES (?, ?, ?, ?, ?)", 
                               (name, category, price, stock, description))
                conn.commit()

            elif action == "delete":
                product_id = request.form['product_id']
                cursor.execute("DELETE FROM Products WHERE product_id = ?", (product_id,))
                conn.commit()

        cursor.execute("SELECT * FROM Products")
        products = cursor.fetchall()

    conn.close()
    return render_template('manage_products.html', products=products)

# Client Interface Route
@app.route('/login')
def login_selection():
    return render_template('login_selection.html')

@app.route('/client_login')
def client_login():
    return render_template('client_login.html')

@app.route('/client')
def client():
    return render_template('client.html')

# Get Products API
@app.route('/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database Connection Error"}), 500

    with conn.cursor() as cursor:
        cursor.execute("SELECT product_id, name, category, price, stock FROM Products")
        products = cursor.fetchall()

    conn.close()

    # Convert the fetched data into a structured JSON format
    product_list = [
        {"id": row[0], "name": row[1], "category": row[2], "price": row[3], "stock": row[4]}
        for row in products
    ]
    return jsonify(product_list)

# Place Order Page
# Renders the order placement form
# ✅ GET request to render the order form (NO CHANGES HERE)
@app.route('/place_order', methods=['GET'])
def place_order():
    product_name = request.args.get('product_name', '')
    price = float(request.args.get('price', 0))
    quantity = int(request.args.get('quantity', 1))  # Default quantity = 1
    total_price = price * quantity  # Calculate total price

    return render_template(
        "place_order.html",
        product_name=product_name,
        price=price,
        quantity=quantity,
        total_price=total_price
    )


# ✅ POST request to submit the order
@app.route('/submit_order_new', methods=['POST'])
def submit_order_new():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database Connection Error"}), 500

    data = request.form
    customer_name = data.get("customer_name")
    address = data.get("address")
    product_name = data.get("product_name")
    quantity = int(data.get("quantity", 1))
    payment_mode = data.get("payment_mode")

    try:
        cursor = conn.cursor()
        cursor.execute("EXEC InsertOrderWithCustomer ?, ?, ?, ?, ?",
                       (customer_name, address, product_name, quantity, payment_mode))
        conn.commit()
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

    return jsonify({"message": "Order placed successfully using stored procedure!"})

# Test Database Connection
@app.route('/test_db')
def test_db():
    conn = get_db_connection()
    if not conn:
        return "Database Connection Error"

    with conn.cursor() as cursor:
        cursor.execute("SELECT TOP 5 * FROM Orders")  # Fix SQL Server syntax
        data = cursor.fetchall()

    conn.close()
    return jsonify(data)

# View Orders Route
@app.route('/orders')
def show_orders():
    conn = get_db_connection()
    if not conn:
        return "Database Connection Error"

    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM Orders")
        orders = cursor.fetchall()

    conn.close()
    return render_template("orders.html", orders=orders)

@app.route('/test_products')
def test_products():
    conn = get_db_connection()
    if not conn:
        return "Database Connection Error"

    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM Products")  # Fetch all products
        products = cursor.fetchall()

    conn.close()
    return jsonify([{"id": row[0], "name": row[1], "category": row[2], "price": row[3], "stock": row[4]} for row in products])

@app.route('/debug_orders')
def debug_orders():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Orders")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([tuple(row) for row in rows])


# Run Flask App
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)

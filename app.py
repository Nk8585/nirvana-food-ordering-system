from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
from decimal import Decimal

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Info123!'
app.config['MYSQL_DB'] = 'nirvana_restaurant'

mysql = MySQL(app)


@app.context_processor
def inject_cart_count():
    cart_count = 0
    if 'user_id' in session:
        try:
            cur = mysql.connection.cursor()
            cur.execute(
                "SELECT COALESCE(SUM(quantity), 0) FROM cart WHERE user_id = %s",
                [session['user_id']],
            )
            result = cur.fetchone()
            if result and result[0] is not None:
                cart_count = int(result[0])
            cur.close()
        except Exception:
            cart_count = 0
    return dict(cart_count=cart_count)

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Sign Up
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']
        
        hashed_password = generate_password_hash(password)
        
        cur = mysql.connection.cursor()
        try:
            cur.execute("INSERT INTO users (name, email, phone, password) VALUES (%s, %s, %s, %s)",
                       (name, email, phone, hashed_password))
            mysql.connection.commit()
            cur.close()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except:
            flash('Email already exists! Please use different email.', 'danger')
            return redirect(url_for('signup'))
    
    return render_template('signup.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", [email])
        user = cur.fetchone()
        cur.close()
        
        if user and check_password_hash(user[4], password):
            session['user_id'] = user[0]
            session['user_name'] = user[1]
            flash(f'Welcome back, {user[1]}!', 'success')
            return redirect(url_for('menu'))
        else:
            flash('Invalid email or password!', 'danger')
            return redirect(url_for('login'))
    
    return render_template('login.html')

# Logout
@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

# Menu Page with Filters
@app.route('/menu')
@login_required
def menu():
    category = request.args.get('category', '')
    min_price = request.args.get('min_price', '')
    max_price = request.args.get('max_price', '')
    sort_by = request.args.get('sort_by', 'name')
    
    cur = mysql.connection.cursor()
    
    query = "SELECT * FROM menu_items WHERE 1=1"
    params = []
    
    if category:
        query += " AND category = %s"
        params.append(category)
    
    if min_price:
        query += " AND price >= %s"
        params.append(float(min_price))
    
    if max_price:
        query += " AND price <= %s"
        params.append(float(max_price))
    
    if sort_by == 'price_low':
        query += " ORDER BY price ASC"
    elif sort_by == 'price_high':
        query += " ORDER BY price DESC"
    elif sort_by == 'popularity':
        query += " ORDER BY popularity DESC"
    else:
        query += " ORDER BY name ASC"
    
    cur.execute(query, params)
    menu_items = cur.fetchall()
    cur.close()
    
    return render_template('menu.html', menu_items=menu_items)

# Add to Cart
@app.route('/add_to_cart/<int:item_id>')
@login_required
def add_to_cart(item_id):
    cur = mysql.connection.cursor()
    
    # Check if item already in cart
    cur.execute("SELECT * FROM cart WHERE user_id = %s AND item_id = %s", 
                (session['user_id'], item_id))
    existing_item = cur.fetchone()
    
    if existing_item:
        cur.execute("UPDATE cart SET quantity = quantity + 1 WHERE user_id = %s AND item_id = %s",
                   (session['user_id'], item_id))
    else:
        cur.execute("INSERT INTO cart (user_id, item_id, quantity) VALUES (%s, %s, 1)",
                   (session['user_id'], item_id))
    
    mysql.connection.commit()
    cur.close()
    flash('Item added to cart!', 'success')
    return redirect(url_for('menu'))

# View Cart
@app.route('/cart')
@login_required
def cart():
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT c.cart_id, m.item_id, m.name, m.price, c.quantity, m.image_url,
               (m.price * c.quantity) as subtotal
        FROM cart c
        JOIN menu_items m ON c.item_id = m.item_id
        WHERE c.user_id = %s
    """, [session['user_id']])
    cart_items = cur.fetchall()
    cur.close()

    subtotal = sum(item[6] for item in cart_items) if cart_items else Decimal("0.00")
    if not isinstance(subtotal, Decimal):
        subtotal = Decimal(str(subtotal))

    delivery_fee = Decimal("40.00")
    tax = (subtotal * Decimal("0.05")).quantize(Decimal("0.01"))
    grand_total = (subtotal + delivery_fee + tax).quantize(Decimal("0.01"))

    return render_template(
        'cart.html',
        cart_items=cart_items,
        subtotal=subtotal,
        delivery_fee=delivery_fee,
        tax=tax,
        grand_total=grand_total,
    )

# Update Cart Quantity
@app.route('/update_cart/<int:cart_id>/<action>')
@login_required
def update_cart(cart_id, action):
    cur = mysql.connection.cursor()
    
    if action == 'increase':
        cur.execute("UPDATE cart SET quantity = quantity + 1 WHERE cart_id = %s AND user_id = %s",
                   (cart_id, session['user_id']))
    elif action == 'decrease':
        cur.execute("SELECT quantity FROM cart WHERE cart_id = %s AND user_id = %s",
                   (cart_id, session['user_id']))
        quantity = cur.fetchone()[0]
        
        if quantity > 1:
            cur.execute("UPDATE cart SET quantity = quantity - 1 WHERE cart_id = %s AND user_id = %s",
                       (cart_id, session['user_id']))
        else:
            cur.execute("DELETE FROM cart WHERE cart_id = %s AND user_id = %s",
                       (cart_id, session['user_id']))
    
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('cart'))

# Remove from Cart
@app.route('/remove_from_cart/<int:cart_id>')
@login_required
def remove_from_cart(cart_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM cart WHERE cart_id = %s AND user_id = %s",
               (cart_id, session['user_id']))
    mysql.connection.commit()
    cur.close()
    flash('Item removed from cart!', 'info')
    return redirect(url_for('cart'))

# Address Management
@app.route('/address', methods=['GET', 'POST'])
@login_required
def address():
    if request.method == 'POST':
        address_line = request.form['address_line']
        city = request.form['city']
        state = request.form['state']
        pincode = request.form['pincode']
        
        cur = mysql.connection.cursor()
        cur.execute("""
            INSERT INTO addresses (user_id, address_line, city, state, pincode)
            VALUES (%s, %s, %s, %s, %s)
        """, (session['user_id'], address_line, city, state, pincode))
        mysql.connection.commit()
        cur.close()
        flash('Address added successfully!', 'success')
        return redirect(url_for('address'))
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM addresses WHERE user_id = %s", [session['user_id']])
    addresses = cur.fetchall()
    cur.close()
    
    return render_template('address.html', addresses=addresses)

# Update Address
@app.route('/update_address/<int:address_id>', methods=['POST'])
@login_required
def update_address(address_id):
    address_line = request.form['address_line']
    city = request.form['city']
    state = request.form['state']
    pincode = request.form['pincode']
    
    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE addresses 
        SET address_line = %s, city = %s, state = %s, pincode = %s
        WHERE address_id = %s AND user_id = %s
    """, (address_line, city, state, pincode, address_id, session['user_id']))
    mysql.connection.commit()
    cur.close()
    flash('Address updated successfully!', 'success')
    return redirect(url_for('address'))

# Delete Address
@app.route('/delete_address/<int:address_id>')
@login_required
def delete_address(address_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM addresses WHERE address_id = %s AND user_id = %s",
               (address_id, session['user_id']))
    mysql.connection.commit()
    cur.close()
    flash('Address deleted successfully!', 'info')
    return redirect(url_for('address'))

# Checkout
@app.route('/checkout')
@login_required
def checkout():
    cur = mysql.connection.cursor()
    
    # Get cart items
    cur.execute("""
        SELECT c.cart_id, m.item_id, m.name, m.price, c.quantity,
               (m.price * c.quantity) as subtotal
        FROM cart c
        JOIN menu_items m ON c.item_id = m.item_id
        WHERE c.user_id = %s
    """, [session['user_id']])
    cart_items = cur.fetchall()

    # Get addresses
    cur.execute("SELECT * FROM addresses WHERE user_id = %s", [session['user_id']])
    addresses = cur.fetchall()

    cur.close()

    from decimal import Decimal

    subtotal = sum(item[5] for item in cart_items) if cart_items else Decimal("0.00")
    if not isinstance(subtotal, Decimal):
        subtotal = Decimal(str(subtotal))

    delivery_fee = Decimal("40.00")
    tax = (subtotal * Decimal("0.05")).quantize(Decimal("0.01"))
    grand_total = (subtotal + delivery_fee + tax).quantize(Decimal("0.01"))

    return render_template(
        'checkout.html',
        cart_items=cart_items,
        addresses=addresses,
        subtotal=subtotal,
        delivery_fee=delivery_fee,
        tax=tax,
        grand_total=grand_total,
    )

# Place Order
@app.route('/place_order', methods=['POST'])
@login_required
def place_order():
    address_id = request.form.get('address_id')
    
    if not address_id:
        flash('Please select a delivery address!', 'warning')
        return redirect(url_for('checkout'))
    
    cur = mysql.connection.cursor()
    
    # Get cart items
    cur.execute("""
        SELECT m.item_id, c.quantity, m.price
        FROM cart c
        JOIN menu_items m ON c.item_id = m.item_id
        WHERE c.user_id = %s
    """, [session['user_id']])
    cart_items = cur.fetchall()
    
    if not cart_items:
        flash('Your cart is empty!', 'warning')
        return redirect(url_for('menu'))
    
    # Calculate total
    total = sum(item[1] * item[2] for item in cart_items)
    
    # Create order
    cur.execute("""
        INSERT INTO orders (user_id, address_id, total_amount, status)
        VALUES (%s, %s, %s, 'Pending')
    """, (session['user_id'], address_id, total))
    order_id = cur.lastrowid
    
    # Add order items
    for item in cart_items:
        cur.execute("""
            INSERT INTO order_items (order_id, item_id, quantity, price)
            VALUES (%s, %s, %s, %s)
        """, (order_id, item[0], item[1], item[2]))
        
        # Update popularity
        cur.execute("""
            UPDATE menu_items SET popularity = popularity + %s
            WHERE item_id = %s
        """, (item[1], item[0]))
    
    # Clear cart
    cur.execute("DELETE FROM cart WHERE user_id = %s", [session['user_id']])
    
    mysql.connection.commit()
    cur.close()
    
    flash('Order placed successfully!', 'success')
    return redirect(url_for('order_success', order_id=order_id))

# Order Success
@app.route('/order_success/<int:order_id>')
@login_required
def order_success(order_id):
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT o.order_id, o.order_date, o.total_amount, o.status,
               a.address_line, a.city, a.state, a.pincode
        FROM orders o
        JOIN addresses a ON o.address_id = a.address_id
        WHERE o.order_id = %s AND o.user_id = %s
    """, (order_id, session['user_id']))
    order = cur.fetchone()
    cur.close()
    
    return render_template('order_success.html', order=order)

# My Orders
@app.route('/my_orders')
@login_required
def my_orders():
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT o.order_id, o.order_date, o.total_amount, o.status,
               a.address_line, a.city
        FROM orders o
        JOIN addresses a ON o.address_id = a.address_id
        WHERE o.user_id = %s
        ORDER BY o.order_date DESC
    """, [session['user_id']])
    orders = cur.fetchall()
    cur.close()
    
    return render_template('my_orders.html', orders=orders)

if __name__ == '__main__':
    app.run(debug=True)

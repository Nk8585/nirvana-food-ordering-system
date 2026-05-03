# Nirvana Restaurant - Online Food Ordering System

A comprehensive web-based food ordering platform for Nirvana Restaurant specializing in authentic North Indian cuisine.

## Features

### User Management
- **User Registration & Login**: Secure authentication system with password hashing
- **Session Management**: Persistent user sessions across pages

### Menu Management
- **Category-wise Menu**: Breakfast, Starters, Main Course (North Indian), and Desserts
- **Advanced Filtering**: Filter by category, price range, and popularity
- **Sorting Options**: Sort by name, price (low to high, high to low), and popularity
- **Menu Items**: Complete with images, descriptions, and pricing

### Shopping Cart
- **Add to Cart**: Easy one-click addition to cart
- **Quantity Management**: Increase/decrease item quantities
- **Real-time Calculations**: Auto-calculated subtotals and totals
- **Cart Persistence**: Cart maintained across sessions

### Order Management
- **Delivery Address**: Add, update, and delete multiple delivery addresses
- **Order Review**: View complete order summary before placing
- **Order Placement**: Seamless checkout process
- **Order History**: Track all previous orders with status
- **Order Tracking**: View order status (Pending, Confirmed, Preparing, Out for Delivery, Delivered)

### Additional Features
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Professional UI**: Bootstrap 5-based modern interface
- **Image Integration**: High-quality food images from Unsplash
- **Price Display**: Clear pricing with tax and delivery fee breakdown
- **Popularity Tracking**: Automatic popularity tracking based on orders

## Technology Stack

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Custom styling with modern design
- **JavaScript (ES6)**: Interactive features and validations
- **Bootstrap 5**: Responsive framework
- **Bootstrap Icons**: Icon library

### Backend
- **Python 3.x**: Server-side programming
- **Flask 3.0**: Web framework
- **Werkzeug**: Security utilities for password hashing

### Database
- **MySQL**: Relational database management
- **Flask-MySQLdb**: MySQL database connector

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- VS Code (recommended) or any Python IDE
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd nirvana-restaurant
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: MySQL Database Setup

1. **Start MySQL Server**
   ```bash
   # On Windows
   net start MySQL80
   
   # On Linux/Mac
   sudo service mysql start
   ```

2. **Login to MySQL**
   ```bash
   mysql -u root -p
   ```

3. **Create Database and Tables**
   ```sql
   source database.sql
   ```
   
   Or manually execute the SQL file content in MySQL Workbench

### Step 4: Configure Database Connection

Edit `app.py` and update the MySQL configuration:
```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_mysql_password'
app.config['MYSQL_DB'] = 'nirvana_restaurant'
```

### Step 5: Run the Application
```bash
python app.py
```

The application will start on `http://127.0.0.1:5000/`

## Project Structure

```
nirvana-restaurant/
│
├── app.py                      # Main Flask application
├── database.sql                # Database schema and sample data
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Custom CSS
│   ├── js/
│   │   └── script.js          # Custom JavaScript
│   └── images/                # Image assets (if any)
│
└── templates/                  # HTML templates
    ├── base.html              # Base template with navbar and footer
    ├── index.html             # Home page
    ├── signup.html            # User registration
    ├── login.html             # User login
    ├── menu.html              # Menu listing with filters
    ├── cart.html              # Shopping cart
    ├── address.html           # Address management
    ├── checkout.html          # Checkout page
    ├── order_success.html     # Order confirmation
    └── my_orders.html         # Order history
```

## Database Schema

### Tables
1. **users**: User account information
2. **menu_items**: Food items with details
3. **cart**: Shopping cart items
4. **addresses**: User delivery addresses
5. **orders**: Order master records
6. **order_items**: Order line items

## Usage Guide

### For Users

1. **Registration**
   - Visit the home page
   - Click "Sign Up"
   - Fill in name, email, phone, and password
   - Submit to create account

2. **Login**
   - Click "Login" in navigation
   - Enter email and password
   - Access menu after successful login

3. **Browsing Menu**
   - View all items by default
   - Use filters to narrow down:
     - Category (Breakfast, Starter, Main Course, Dessert)
     - Price range (min and max)
     - Sort by name, price, or popularity

4. **Ordering**
   - Click "Add" button on desired items
   - Items added to cart automatically
   - View cart to review items
   - Adjust quantities or remove items
   - Proceed to checkout

5. **Checkout**
   - Add delivery address if not already saved
   - Select delivery address
   - Review order summary
   - Place order
   - View confirmation page

6. **Order Tracking**
   - Navigate to "My Orders"
   - View all past orders with status
   - Track current orders

## Features Demonstration

### Filter by Category
Select "Breakfast" from category dropdown to see only breakfast items.

### Filter by Price
Set min price to 100 and max price to 200 to see items in that range.

### Sort by Popularity
Select "Popularity" from sort dropdown to see most ordered items first.

### Add Multiple Items
Add various items from different categories to cart.

### Update Cart
Increase or decrease quantities using +/- buttons.

### Multiple Addresses
Add home address, office address, etc., for different delivery locations.

## Security Features

- **Password Hashing**: Passwords stored using Werkzeug's security utilities
- **Session Management**: Secure session handling with Flask
- **SQL Injection Prevention**: Parameterized queries
- **Login Required**: Protected routes require authentication
- **CSRF Protection**: Built-in Flask protection

## Customization

### Adding New Menu Items
```sql
INSERT INTO menu_items (name, description, category, price, image_url, popularity) 
VALUES ('New Dish', 'Description', 'Main Course', 250.00, 'image_url', 0);
```

### Changing Theme Colors
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

### Modifying Delivery Fee
Edit `app.py` in cart and checkout routes to change the ₹40 delivery fee.

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL service is running
- Check username and password in app.py
- Verify database name exists

### Module Not Found Error
```bash
pip install -r requirements.txt --upgrade
```

### Port Already in Use
Change port in app.py:
```python
app.run(debug=True, port=5001)
```

### Image Not Loading
Check internet connection as images are loaded from Unsplash CDN.

## Future Enhancements

- Payment gateway integration (Razorpay, PayPal)
- Email notifications for orders
- SMS alerts for order updates
- Admin panel for managing menu and orders
- Coupon and discount system
- Real-time order tracking with maps
- Customer reviews and ratings
- Wishlist functionality
- Social media integration

## Development Best Practices

### Running in Development Mode
```bash
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development     # Windows
python app.py
```

### Running in Production
- Use Gunicorn or uWSGI
- Set debug=False
- Use environment variables for sensitive data
- Enable HTTPS
- Set up proper logging

## Credits

- **Images**: Unsplash (https://unsplash.com)
- **Icons**: Bootstrap Icons
- **Framework**: Bootstrap 5
- **Backend**: Flask

## License

This project is created for educational purposes.

## Contact

For any queries or support, please contact:
- Email: info@nirvana.com
- Phone: +91 98765 43210

---

**Developed as a Senior Software Developer Project**
**Technology Stack: HTML5, CSS3, JavaScript, Bootstrap 5, Python Flask, MySQL**

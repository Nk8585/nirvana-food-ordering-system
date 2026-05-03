# Nirvana Restaurant - Complete Setup Guide

## Quick Start Guide

Follow these steps to get the Nirvana Restaurant website up and running on your local machine.

## Prerequisites Installation

### 1. Install Python (if not already installed)

**Windows:**
1. Download Python from https://www.python.org/downloads/
2. Run the installer
3. ✅ Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```cmd
   python --version
   pip --version
   ```

   If `python` is not recognized on Windows, try:
   ```cmd
   py --version
   py -m pip --version
   ```
   For best compatibility with the included MySQL driver, Python 3.10–3.14 are supported (this guide was tested with Python 3.14.3).

**Mac:**
```bash
# Using Homebrew
brew install python3
```

**Linux:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. Install MySQL

**Windows:**
1. Download MySQL Installer from https://dev.mysql.com/downloads/installer/
2. Run installer and select "Developer Default"
3. Set root password (remember this!)
4. Complete installation
5. MySQL Workbench will be installed automatically

**Mac:**
```bash
brew install mysql
brew services start mysql
mysql_secure_installation
```

**Linux:**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo mysql_secure_installation
```

### 3. Install VS Code (Recommended)

Download from: https://code.visualstudio.com/

## Step-by-Step Setup

### Step 1: Extract Project Files

1. Extract the `nirvana-restaurant` folder to your desired location
2. Open VS Code
3. File → Open Folder → Select `nirvana-restaurant` folder

### Step 2: Set Up Python Virtual Environment (Recommended)

**Windows (CMD):**
```cmd
cd nirvana-restaurant
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
cd nirvana-restaurant
python -m venv venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

If you are prompted about the execution policy change, type `Y` and press Enter.

**Mac/Linux:**
```bash
cd nirvana-restaurant
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal.

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

On Windows, run this **after activating** `venv` so that all packages are installed into the virtual environment.

**If you encounter errors:**

For Windows:
```cmd
# Install Microsoft C++ Build Tools first
# Download from: https://visualstudio.microsoft.com/downloads/
# Select "C++ build tools" during installation

# Then install mysqlclient
pip install mysqlclient
```

For Mac:
```bash
brew install mysql-client
pip install mysqlclient
```

For Linux:
```bash
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
pip install mysqlclient
```

### Step 4: Set Up MySQL Database

#### Option A: Using MySQL Command Line

1. **Open Command Prompt/Terminal**

2. **Login to MySQL:**
   ```bash
   mysql -u root -p
   ```
   Enter your MySQL root password when prompted.

3. **Create Database:**
   ```sql
   CREATE DATABASE nirvana_restaurant;
   USE nirvana_restaurant;
   ```

4. **Import Database Schema:**
   ```sql
   source /path/to/database.sql;
   -- Replace /path/to/ with actual path to your database.sql file
   -- Windows example: source C:/nirvana-restaurant/database.sql;
   -- Mac/Linux example: source /home/user/nirvana-restaurant/database.sql;
   ```

   On Windows, an alternative (often easier) way from Command Prompt is:
   ```cmd
   cd C:\path\to\nirvana-restaurant
   mysql -u root -p < database.sql
   ```
   This will create the `nirvana_restaurant` database, all tables, and sample data in one step.

5. **Verify Tables:**
   ```sql
   SHOW TABLES;
   SELECT * FROM menu_items;
   exit;
   ```

#### Option B: Using MySQL Workbench (Easier for Beginners)

1. Open MySQL Workbench
2. Connect to Local MySQL Server (enter root password)
3. Click "Server" → "Data Import"
4. Select "Import from Self-Contained File"
5. Browse and select `database.sql`
6. Under "Default Target Schema", select "nirvana_restaurant" or create new
7. Click "Start Import"
8. Refresh schemas to verify

### Step 5: Configure Application

1. **Open `app.py` in VS Code**

2. **Update MySQL Configuration (lines 10-13):**
   ```python
   app.config['MYSQL_HOST'] = 'localhost'
   app.config['MYSQL_USER'] = 'root'  # Your MySQL username
   app.config['MYSQL_PASSWORD'] = 'your_actual_password'  # Your MySQL password
   app.config['MYSQL_DB'] = 'nirvana_restaurant'
   ```

3. **Save the file (Ctrl+S or Cmd+S)**

### Step 6: Run the Application

1. **Make sure virtual environment is activated** (you should see `(venv)`)

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **You should see output like:**
   ```
   * Serving Flask app 'app'
   * Debug mode: on
   WARNING: This is a development server.
   * Running on http://127.0.0.1:5000
   ```

4. **Open your web browser and visit:**
   ```
   http://127.0.0.1:5000
   ```
   or
   ```
   http://localhost:5000
   ```

### Step 7: Test the Application

1. **Home Page**: You should see the Nirvana Restaurant home page
2. **Sign Up**: Create a new user account
3. **Login**: Login with your new account
4. **Browse Menu**: View and filter menu items
5. **Add to Cart**: Add items to your cart
6. **Checkout**: Complete an order

## Testing the Features

### 1. User Registration
- Click "Sign Up"
- Enter details:
  - Name: John Doe
  - Email: john@example.com
  - Phone: 9876543210
  - Password: test123
- Click "Sign Up"

### 2. Login
- Use the credentials you just created
- You'll be redirected to the menu page

### 3. Filter Menu
- **By Category**: Select "Breakfast" from category dropdown
- **By Price**: Set min=50, max=150
- **Sort**: Select "Popularity" to see popular items first

### 4. Add Items to Cart
- Click "Add" button on any item
- Check cart icon in navbar (should show items)
- Click "Cart" to view

### 5. Manage Addresses
- Click "Addresses" in navbar
- Add a delivery address:
  - Address: 123 Main Street
  - City: Mumbai
  - State: Maharashtra
  - Pincode: 400001

### 6. Checkout & Place Order
- Go to Cart
- Click "Proceed to Checkout"
- Select delivery address
- Review order
- Click "Place Order"

### 7. View Orders
- Click "My Orders" in navbar
- See your order history

## Common Issues and Solutions

### Issue 0: `python` or `pip` is not recognized
**Solution:**
- On Windows, make sure you checked **"Add Python to PATH"** during installation.
- Close and reopen your terminal after installing Python.
- If `python` still does not work, try:
  ```cmd
  py --version
  py -m pip --version
  ```
  and use `py` instead of `python` in the commands above.

### Issue 1: "Module not found" error
**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Issue 2: MySQL connection error
**Solutions:**
- Check if MySQL service is running:
  - Windows: Services → MySQL → Start
  - Mac: `brew services start mysql`
  - Linux: `sudo service mysql start`
- Verify username and password in app.py
- Check database name is correct

### Issue 3: Port 5000 already in use
**Solution:**
Edit `app.py`, change last line:
```python
app.run(debug=True, port=5001)
```

### Issue 4: mysqlclient installation fails
**Windows Solution:**
1. Install Visual C++ Build Tools
2. Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
3. Install "Desktop development with C++"
4. Restart and try again

### Issue 5: Images not loading
**Solution:**
- Check internet connection (images load from Unsplash CDN)
- If no internet, replace image URLs in database.sql with local images

### Issue 6: Session errors
**Solution:**
Change secret key in app.py:
```python
app.secret_key = 'your-new-unique-secret-key-12345'
```

## Project File Descriptions

```
nirvana-restaurant/
│
├── app.py                    # Main Flask application with all routes
├── database.sql              # Database schema + sample menu items
├── requirements.txt          # Python package dependencies
├── README.md                 # Project documentation
├── SETUP_GUIDE.md           # This file - setup instructions
├── .env.example             # Environment variables template
│
├── static/                   # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css        # Custom styles
│   └── js/
│       └── script.js        # JavaScript functionality
│
└── templates/                # HTML templates
    ├── base.html            # Base template (navbar, footer)
    ├── index.html           # Home page
    ├── signup.html          # Registration page
    ├── login.html           # Login page
    ├── menu.html            # Menu with filters
    ├── cart.html            # Shopping cart
    ├── address.html         # Address management
    ├── checkout.html        # Order checkout
    ├── order_success.html   # Order confirmation
    └── my_orders.html       # Order history
```

## Development Tips

### Running in Debug Mode
Already enabled by default:
```python
app.run(debug=True)
```

### Auto-reload on File Changes
Flask debug mode automatically reloads when you save changes.

### Viewing Database
Use MySQL Workbench to view/edit database directly.

### Stopping the Server
Press `Ctrl+C` in the terminal

### Deactivating Virtual Environment
```bash
deactivate
```

## Next Steps

After successful setup:

1. **Customize the Application:**
   - Add your own menu items
   - Change colors in style.css
   - Add your restaurant logo

2. **Add More Features:**
   - Implement payment gateway
   - Add email notifications
   - Create admin panel

3. **Deploy to Production:**
   - Use Gunicorn or uWSGI
   - Deploy on Heroku, AWS, or DigitalOcean
   - Set up SSL certificate

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Verify all prerequisites are installed
3. Ensure MySQL is running
4. Check Python and Flask versions
5. Review configuration in app.py

## Database Sample Data

The database comes pre-populated with:
- 4 Breakfast items
- 5 Starter items
- 8 Main Course items (North Indian)
- 5 Dessert items

Total: 22 menu items with images and descriptions.

## Testing Different User Scenarios

### Scenario 1: Quick Order
1. Login
2. Add 3-4 items quickly
3. Go to cart
4. Checkout immediately

### Scenario 2: Browse and Filter
1. Login
2. Filter by "Main Course"
3. Sort by "Price: Low to High"
4. Add items
5. Check cart

### Scenario 3: Multiple Addresses
1. Login
2. Add home address
3. Add office address
4. Place order with home address
5. Place another order with office address

## Congratulations!

If you've reached this point, your Nirvana Restaurant website should be fully functional!

Enjoy exploring the features and feel free to customize it further.

---

**Need Help?** Review the error messages and this guide carefully.
**Want to Learn More?** Check Flask documentation at https://flask.palletsprojects.com/

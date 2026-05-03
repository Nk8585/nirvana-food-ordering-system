# Nirvana Restaurant – Database Setup Guide

This guide explains how to set up the **MySQL database** for the Nirvana Restaurant project so that features like **sign up, login, cart, checkout, and orders** work correctly.

The steps assume you have:

- MySQL Server installed on your machine
- The `nirvana-restaurant` project folder extracted on your system

---

## 1. Locate the SQL file

In the project root you will find:

- `database.sql` – creates the `nirvana_restaurant` database, all tables, and inserts sample menu items

Make sure you know the full path to the project folder, for example (Windows):

- `C:\Users\<your-username>\Downloads\nirvana-restaurant\nirvana-restaurant`

---

## 2. Start the MySQL server

Make sure the MySQL service is running:

- **Windows**:  
  - Open “Services” app  
  - Find the MySQL service (e.g. `MySQL80`)  
  - Start it if it is not already running

- **Mac (Homebrew)**:
  ```bash
  brew services start mysql
  ```

- **Linux (Debian/Ubuntu)**:
  ```bash
  sudo systemctl start mysql
  ```

---

## 3. Create the database using the command line (recommended)

### 3.1 Windows (Command Prompt or PowerShell)

1. Open **Command Prompt** or **PowerShell**.
2. Change directory to the project root (adjust the path if needed):
   ```cmd
   cd C:\Users\<your-username>\Downloads\nirvana-restaurant\nirvana-restaurant
   ```
3. Run the following command to create the database, tables, and sample data:
   ```cmd
   mysql -u root -p < database.sql
   ```
4. Enter your **MySQL root password** when prompted.

If you use a different MySQL user, replace `root` with that username:

```cmd
mysql -u your_user -p < database.sql
```

### 3.2 Mac / Linux (Terminal)

1. Open a terminal.
2. Change to the project root:
   ```bash
   cd /path/to/nirvana-restaurant/nirvana-restaurant
   ```
3. Run:
   ```bash
   mysql -u root -p < database.sql
   ```
4. Enter your MySQL password when prompted.

---

## 4. Alternative: Using the MySQL interactive shell

If you prefer to run commands manually:

1. Open a terminal / Command Prompt.
2. Start the MySQL shell:
   ```bash
   mysql -u root -p
   ```
3. Inside the MySQL prompt, run:
   ```sql
   SOURCE /full/path/to/database.sql;
   -- Example (Windows):
   -- SOURCE C:/Users/<your-username>/Downloads/nirvana-restaurant/nirvana-restaurant/database.sql;
   ```

This will:

- Create the database `nirvana_restaurant` (if it doesn’t already exist)
- Create all required tables
- Insert sample `menu_items` data

---

## 5. Verify the database

After running `database.sql`, you can verify that everything is set up correctly.

1. Open the MySQL shell:
   ```bash
   mysql -u root -p
   ```
2. Run:
   ```sql
   USE nirvana_restaurant;
   SHOW TABLES;
   SELECT * FROM menu_items LIMIT 5;
   ```

You should see tables like:

- `users`
- `menu_items`
- `cart`
- `addresses`
- `orders`
- `order_items`

and a few rows in `menu_items`.

---

## 6. Configure the Flask app to use this database

In `app.py` you will find the MySQL configuration:

```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_password'
app.config['MYSQL_DB'] = 'nirvana_restaurant'
```

Update these values to match your MySQL setup:

- `MYSQL_USER` – usually `root` on a local machine, or a custom user if you created one
- `MYSQL_PASSWORD` – your actual MySQL password
- `MYSQL_DB` – should remain `nirvana_restaurant` unless you intentionally used a different name

Save the file after editing.

> Note: There is also a `.env.example` file in the project which documents the same settings. At the moment, the app reads configuration directly from `app.py`, so updating `app.py` is required.

---

## 7. Test sign up and login

Once the database is created and `app.py` is configured:

1. Make sure your virtual environment is active and dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Flask app from the project root:
   ```bash
   python app.py
   ```
3. Open your browser and go to:
   - `http://127.0.0.1:5000` or  
   - `http://localhost:5000`
4. Test:
   - **Sign Up**: create a new user
   - **Login**: log in with the same credentials

If sign up and login work without database errors, your DB setup is complete.

---

## 8. Common database-related issues

### 8.1 `1049 (42000): Unknown database 'nirvana_restaurant'`

**Cause**: `database.sql` was not applied, or the DB name was changed.

**Fix**:

- Re-run the import:
  ```bash
  mysql -u root -p < database.sql
  ```
- Or adjust `MYSQL_DB` in `app.py` to match the actual database name.

### 8.2 `Access denied for user 'root'@'localhost'`

**Cause**: Wrong username or password in `app.py`.

**Fix**:

- Confirm you can log in from a terminal:
  ```bash
  mysql -u root -p
  ```
- Update `MYSQL_USER` / `MYSQL_PASSWORD` in `app.py` to the values that work.

### 8.3 Tables exist but are empty

**Cause**: `database.sql` was partially executed or modified.

**Fix**:

- Drop and recreate the database:
  ```sql
  DROP DATABASE nirvana_restaurant;
  ```
- Re-run:
  ```bash
  mysql -u root -p < database.sql
  ```

---

After completing these steps, the Nirvana Restaurant application will have a fully initialized database, and you will be able to use sign up, login, cart, and ordering features without additional DB configuration.


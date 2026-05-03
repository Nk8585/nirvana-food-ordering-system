# Nirvana Restaurant - Quick Reference Card

## 🚀 Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
mysql -u root -p
source database.sql
```

### 3. Run Application
```bash
python app.py
```
Visit: http://localhost:5000

## 📁 File Structure Quick View

```
nirvana-restaurant/
├── app.py              ← Main Flask app
├── database.sql        ← Database setup
├── requirements.txt    ← Dependencies
├── static/
│   ├── css/style.css  ← Styles
│   └── js/script.js   ← Scripts
└── templates/         ← HTML pages (10 files)
```

## 🔑 Key Configuration

**Edit app.py (Lines 10-13):**
```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'YOUR_PASSWORD'
app.config['MYSQL_DB'] = 'nirvana_restaurant'
```

## 🎯 Features Checklist

✅ User Registration & Login
✅ Menu with 22 items (4 categories)
✅ Filter by: Category, Price, Popularity
✅ Shopping Cart (Add/Update/Remove)
✅ Multiple Delivery Addresses
✅ Order Management
✅ Order History
✅ Responsive Design (Mobile/Tablet/Desktop)

## 🗄️ Database Tables

1. **users** - User accounts
2. **menu_items** - Food catalog
3. **cart** - Shopping cart
4. **addresses** - Delivery locations
5. **orders** - Order master
6. **order_items** - Order details

## 🌐 Routes Overview

| URL | Purpose |
|-----|---------|
| / | Home page |
| /signup | Register |
| /login | Login |
| /menu | Browse menu |
| /cart | View cart |
| /checkout | Checkout |
| /my_orders | Order history |
| /address | Manage addresses |

## 🧪 Test Account

After running, create test account:
- Email: test@example.com
- Password: test123
- Phone: 9876543210

## 🎨 Categories

1. **Breakfast** (4 items) - ₹60-90
2. **Starter** (5 items) - ₹40-180
3. **Main Course** (8 items) - ₹140-230
4. **Dessert** (5 items) - ₹50-90

## 🔧 Common Commands

### Start MySQL
```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo service mysql start
```

### Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Stop Flask Server
```
Ctrl + C
```

## 🐛 Quick Troubleshooting

**MySQL Error?**
→ Check service is running, verify password

**Port 5000 in use?**
→ Change port in app.py: `app.run(port=5001)`

**Module not found?**
→ Run: `pip install -r requirements.txt`

**Images not loading?**
→ Check internet connection (uses Unsplash CDN)

## 📊 Sample Data

**Total Items**: 22
**Price Range**: ₹40 - ₹230
**Average Price**: ₹125

**Most Popular**:
- Paneer Butter Masala (95)
- Veg Biryani (92)
- Samosa (90)

## 🎯 Admin Credentials

No admin panel in current version.
Future enhancement planned.

## 📱 Responsive Breakpoints

- **Mobile**: < 768px
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px

## 🔐 Security Features

✅ Password hashing (Werkzeug)
✅ Session management
✅ SQL injection prevention
✅ Form validation
✅ Login protection

## 📈 Performance

- **Page Load**: < 1 second
- **Database Queries**: Optimized with JOINs
- **Images**: CDN-hosted
- **Caching**: Session-based cart

## 🚀 Deployment Checklist

Before deploying to production:

□ Change secret_key in app.py
□ Set debug=False
□ Use environment variables
□ Set up SSL certificate
□ Configure production database
□ Use Gunicorn/uWSGI
□ Set up logging
□ Enable HTTPS

## 📞 Support

- Documentation: README.md
- Setup Guide: SETUP_GUIDE.md
- Project Info: PROJECT_SUMMARY.md

## 🎓 Technologies Used

**Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
**Backend**: Python, Flask
**Database**: MySQL
**IDE**: VS Code

## 📝 File Counts

- Python: 1 file
- SQL: 1 file
- HTML: 10 files
- CSS: 1 file
- JavaScript: 1 file
- Docs: 4 files
- **Total**: 18 files

## ⚡ Performance Tips

1. Use virtual environment
2. Keep dependencies updated
3. Optimize database queries
4. Enable caching
5. Compress static files
6. Use CDN for assets

## 🎉 Success Indicators

✅ App starts without errors
✅ Can create account
✅ Can login successfully
✅ Menu displays with images
✅ Filters work correctly
✅ Can add items to cart
✅ Can place order
✅ Order appears in history

## 🔄 Development Workflow

1. Start MySQL
2. Activate virtual environment
3. Run Flask app
4. Make changes
5. Test in browser
6. Changes auto-reload (debug mode)

## 💾 Backup Commands

```bash
# Backup database
mysqldump -u root -p nirvana_restaurant > backup.sql

# Restore database
mysql -u root -p nirvana_restaurant < backup.sql
```

## 🎨 Color Scheme

- **Primary**: #ff6b35 (Orange)
- **Secondary**: #004e89 (Blue)
- **Success**: #28a745 (Green)
- **Dark**: #212529 (Almost Black)
- **Light**: #f8f9fa (Light Gray)

---

**Quick Start Complete!**
For detailed instructions, see SETUP_GUIDE.md

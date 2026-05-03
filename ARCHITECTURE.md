# Nirvana Restaurant - Application Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                     (Chrome, Firefox, Safari)                    │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Requests
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK WEB SERVER                            │
│                         (Port 5000)                              │
│                                                                   │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    ROUTES (app.py)                        │  │
│  │                                                           │  │
│  │  / (Home)          /signup          /login               │  │
│  │  /menu            /cart             /checkout            │  │
│  │  /address         /my_orders        /place_order         │  │
│  └───────────────────────────────────────────────────────────┘  │
│                             │                                    │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              BUSINESS LOGIC LAYER                        │  │
│  │                                                           │  │
│  │  • Authentication (Login/Signup)                         │  │
│  │  • Session Management                                    │  │
│  │  • Cart Operations (Add/Update/Remove)                   │  │
│  │  • Order Processing                                      │  │
│  │  • Address Management                                    │  │
│  │  • Filtering & Sorting                                   │  │
│  └───────────────────────────────────────────────────────────┘  │
│                             │                                    │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │            TEMPLATE RENDERING (Jinja2)                   │  │
│  │                                                           │  │
│  │  base.html → index.html, menu.html, cart.html, etc.     │  │
│  └───────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ SQL Queries (MySQLdb)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      MySQL DATABASE                              │
│                  (nirvana_restaurant)                            │
│                                                                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │  users   │  │menu_items│  │   cart   │  │addresses │        │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘        │
│                                                                   │
│  ┌──────────┐  ┌──────────┐                                     │
│  │  orders  │  │order_items│                                    │
│  └──────────┘  └──────────┘                                     │
└─────────────────────────────────────────────────────────────────┘


                      STATIC FILES (CDN + Local)
┌─────────────────────────────────────────────────────────────────┐
│  Bootstrap 5 CSS/JS (CDN)                                        │
│  Bootstrap Icons (CDN)                                           │
│  Unsplash Images (CDN)                                           │
│  Custom CSS (/static/css/style.css)                             │
│  Custom JS (/static/js/script.js)                               │
└─────────────────────────────────────────────────────────────────┘
```

## User Flow Diagram

### New User Journey
```
START
  │
  ├──> Visit Home Page (/)
  │         │
  │         ├──> View Features
  │         ├──> View Categories
  │         │
  │         └──> Click "Sign Up"
  │                  │
  │                  ├──> Fill Registration Form
  │                  │    (Name, Email, Phone, Password)
  │                  │
  │                  ├──> Submit Form
  │                  │
  │                  ├──> Account Created ✓
  │                  │
  │                  └──> Redirect to Login
  │                           │
  └──────────────────────────>┘
                               │
                         Login Successful
                               │
                               ▼
                        Browse Menu (/menu)
```

### Ordering Flow
```
Menu Page (/menu)
  │
  ├──> Apply Filters
  │    ├── Category: Breakfast/Starter/Main/Dessert
  │    ├── Price Range: Min - Max
  │    └── Sort: Name/Price/Popularity
  │
  ├──> View Filtered Items
  │
  ├──> Click "Add" on Items
  │         │
  │         └──> Items Added to Cart ✓
  │
  └──> Click "Cart" in Navbar
            │
            ├──> View Cart Items
            ├──> Update Quantities (+/-)
            ├──> Remove Items (if needed)
            │
            └──> Click "Proceed to Checkout"
                      │
                      ├──> Select/Add Delivery Address
                      ├──> Review Order Summary
                      ├──> View Total Amount
                      │
                      └──> Click "Place Order"
                                │
                                ├──> Order Placed ✓
                                │
                                └──> Order Confirmation Page
                                          │
                                          ├──> View Order Details
                                          │
                                          └──> Go to "My Orders"
                                                    │
                                                    └──> Track Order Status
```

## Data Flow Diagram

### Add to Cart Flow
```
User clicks "Add"
      │
      ├──> Flask Route: /add_to_cart/<item_id>
      │
      ├──> Check if item already in cart
      │    │
      │    ├──> YES: UPDATE quantity + 1
      │    │
      │    └──> NO:  INSERT new cart record
      │
      ├──> Commit to Database
      │
      ├──> Flash Success Message
      │
      └──> Redirect to Menu Page
                │
                └──> Cart icon updates (session)
```

### Place Order Flow
```
User clicks "Place Order"
      │
      ├──> Validate Address Selected
      │
      ├──> Get All Cart Items (SQL JOIN)
      │
      ├──> Calculate Total Amount
      │
      ├──> Create Order Record
      │         │
      │         ├──> INSERT into orders table
      │         │    (user_id, address_id, total, status)
      │         │
      │         └──> Get order_id
      │
      ├──> Create Order Items
      │         │
      │         └──> For each cart item:
      │              ├──> INSERT into order_items
      │              └──> UPDATE item popularity
      │
      ├──> Clear User Cart
      │         │
      │         └──> DELETE from cart
      │
      ├──> Commit Transaction
      │
      └──> Redirect to Order Success
                │
                └──> Display Order Details
```

## Component Interaction

```
┌──────────────┐
│   Browser    │
│   (Client)   │
└──────┬───────┘
       │
       │ 1. HTTP Request
       ▼
┌──────────────┐
│    Flask     │
│   Routes     │
└──────┬───────┘
       │
       │ 2. Process Request
       ▼
┌──────────────┐
│  Business    │
│    Logic     │
└──────┬───────┘
       │
       │ 3. Database Query
       ▼
┌──────────────┐
│    MySQL     │
│   Database   │
└──────┬───────┘
       │
       │ 4. Return Data
       ▼
┌──────────────┐
│   Template   │
│   Rendering  │
└──────┬───────┘
       │
       │ 5. HTML Response
       ▼
┌──────────────┐
│   Browser    │
│  (Display)   │
└──────────────┘
```

## Session Management

```
User Login
    │
    ├──> Verify Credentials
    │    ├── Hash Password
    │    └── Compare with Database
    │
    ├──> Create Session
    │    ├── session['user_id'] = id
    │    └── session['user_name'] = name
    │
    └──> Session Active
              │
              ├──> Access Protected Routes
              │    ├── /menu
              │    ├── /cart
              │    ├── /checkout
              │    └── /my_orders
              │
              └──> Logout
                    │
                    ├── Clear Session
                    └── Redirect to Home
```

## Database Relationships

```
┌──────────┐
│  users   │
└────┬─────┘
     │ 1
     │
     │ N
     ├──────────┐
     │          │
     ▼          ▼
┌──────────┐ ┌──────────┐
│   cart   │ │addresses │
└──────────┘ └────┬─────┘
     │            │ 1
     │ N          │
     ▼            │ N
┌──────────┐     ▼
│menu_items│ ┌──────────┐
└────┬─────┘ │  orders  │
     │ 1     └────┬─────┘
     │            │ 1
     │ N          │
     │            │ N
     │            ▼
     │       ┌──────────┐
     └──────>│order_items│
             └──────────┘

Legend:
1 = One
N = Many
```

## Security Flow

```
Password Security:
  User Input → Hash (Werkzeug) → Store in DB
  Login → Input Password → Hash → Compare → Allow/Deny

Session Security:
  Login → Generate Session → Store in Cookie → Verify on Each Request

SQL Security:
  User Input → Parameterized Query → MySQL → Safe Execution

Route Security:
  Protected Route → Check Session → Allow/Redirect to Login
```

## Request-Response Cycle

```
1. Browser sends HTTP GET /menu
         ↓
2. Flask receives request
         ↓
3. Check if user is logged in (@login_required)
         ↓
4. Execute SQL query with filters
         ↓
5. Fetch menu items from database
         ↓
6. Render menu.html template with data
         ↓
7. Send HTML response to browser
         ↓
8. Browser displays rendered page
         ↓
9. CSS/JS loads from static folder
         ↓
10. Page fully loaded and interactive
```

## Deployment Architecture (Future)

```
┌─────────────────────────────────────────┐
│         Internet Users                  │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│     Load Balancer (Nginx/Apache)        │
└──────────────┬──────────────────────────┘
               │
        ┌──────┴──────┐
        │             │
        ▼             ▼
┌──────────────┐ ┌──────────────┐
│ App Server 1 │ │ App Server 2 │
│  (Gunicorn)  │ │  (Gunicorn)  │
└──────┬───────┘ └──────┬────────┘
       │                │
       └────────┬───────┘
                │
                ▼
┌─────────────────────────────────────────┐
│        MySQL Database Server            │
└─────────────────────────────────────────┘
```

---

**This architecture provides:**
- Scalability
- Security
- Maintainability
- Performance
- User-friendly experience

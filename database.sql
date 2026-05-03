-- Create Database
CREATE DATABASE IF NOT EXISTS nirvana_restaurant;
USE nirvana_restaurant;

-- Users Table
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Menu Items Table
CREATE TABLE menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    category ENUM('Breakfast', 'Starter', 'Main Course', 'Dessert') NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    image_url VARCHAR(255),
    is_available BOOLEAN DEFAULT TRUE,
    popularity INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Cart Table
CREATE TABLE cart (
    cart_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    item_id INT NOT NULL,
    quantity INT DEFAULT 1,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES menu_items(item_id) ON DELETE CASCADE
);

-- Addresses Table
CREATE TABLE addresses (
    address_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    address_line VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    pincode VARCHAR(10) NOT NULL,
    is_default BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Orders Table
CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    address_id INT NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status ENUM('Pending', 'Confirmed', 'Preparing', 'Out for Delivery', 'Delivered', 'Cancelled') DEFAULT 'Pending',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (address_id) REFERENCES addresses(address_id)
);

-- Order Items Table
CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    item_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES menu_items(item_id)
);

-- Insert Sample Menu Items

-- Breakfast Items
INSERT INTO menu_items (name, description, category, price, image_url, popularity) VALUES
('Aloo Paratha', 'Stuffed potato flatbread with butter and curd', 'Breakfast', 80.00, '/nirvana-restaurant/item/breakfast/aloo paratha.jpeg', 50),
('Poha', 'Flattened rice with onions, peas and spices', 'Breakfast', 60.00, 'https://images.pexels.com/photos/14881026/pexels-photo-14881026.jpeg?auto=compress&cs=tinysrgb&w=400', 40),
('Masala Dosa', 'Crispy rice crepe with spiced potato filling', 'Breakfast', 90.00, 'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=400', 70),
('Idli Sambhar', 'Steamed rice cakes with lentil soup', 'Breakfast', 70.00, 'https://images.pexels.com/photos/4331491/pexels-photo-4331491.jpeg?auto=compress&cs=tinysrgb&w=400', 45);

-- Starters
INSERT INTO menu_items (name, description, category, price, image_url, popularity) VALUES
('Paneer Tikka', 'Grilled cottage cheese marinated in spices', 'Starter', 180.00, 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=400', 85),
('Samosa', 'Crispy pastry filled with spiced potatoes', 'Starter', 40.00, 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=400', 90),
('Veg Pakora', 'Mixed vegetable fritters', 'Starter', 100.00, 'https://images.pexels.com/photos/13524671/pexels-photo-13524671.jpeg?auto=compress&cs=tinysrgb&w=400', 60),
('Hara Bhara Kabab', 'Spinach and peas patties', 'Starter', 150.00, 'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=400', 55),
('Papdi Chaat', 'Crispy crackers with yogurt and chutneys', 'Starter', 80.00, 'https://images.pexels.com/photos/13063292/pexels-photo-13063292.jpeg?auto=compress&cs=tinysrgb&w=400', 65);

-- Main Course (North Indian)
INSERT INTO menu_items (name, description, category, price, image_url, popularity) VALUES
('Paneer Butter Masala', 'Cottage cheese in creamy tomato gravy', 'Main Course', 220.00, 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400', 95),
('Dal Makhani', 'Black lentils cooked in butter and cream', 'Main Course', 180.00, 'https://images.unsplash.com/photo-1546833998-877b37c2e5c6?w=400', 88),
('Chole Bhature', 'Spicy chickpeas with fried bread', 'Main Course', 140.00, 'https://images.unsplash.com/photo-1626132647523-66f3bf380027?w=400', 80),
('Palak Paneer', 'Cottage cheese in spinach gravy', 'Main Course', 200.00, 'https://images.unsplash.com/photo-1645177628172-a94c1f96e6db?w=400', 75),
('Kadai Paneer', 'Cottage cheese with bell peppers in spicy gravy', 'Main Course', 210.00, 'https://images.pexels.com/photos/9609835/pexels-photo-9609835.jpeg?auto=compress&cs=tinysrgb&w=400', 70),
('Rajma Chawal', 'Kidney beans curry with rice', 'Main Course', 150.00, 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=400', 65),
('Shahi Paneer', 'Royal cottage cheese in cashew gravy', 'Main Course', 230.00, 'https://images.pexels.com/photos/12392813/pexels-photo-12392813.jpeg?auto=compress&cs=tinysrgb&w=400', 82),
('Veg Biryani', 'Aromatic rice with mixed vegetables', 'Main Course', 180.00, 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400', 92);

-- Desserts

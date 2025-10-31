# Aarongora E-Commerce Platform - Setup Guide

## Quick Start Guide

### Prerequisites Check
Before starting, ensure you have:
- ✅ Python 3.10 or higher
- ✅ Node.js 18 or higher  
- ✅ MongoDB 6.0 or higher (running)
- ✅ Git installed

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd Aarongora
```

### Step 2: Backend Setup

#### 2.1 Create Virtual Environment
```bash
cd backend
python3 -m venv venv
```

#### 2.2 Activate Virtual Environment
**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

#### 2.3 Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 2.4 Configure Environment Variables
```bash
cp .env.example .env
```

Edit `.env` file and update the following:
- `SECRET_KEY`: Generate a secure secret key
- `MONGO_DB_NAME`: Your MongoDB database name (default: aarongora_db)
- `MONGO_HOST`: MongoDB host (default: localhost)
- `MONGO_PORT`: MongoDB port (default: 27017)
- `MONGO_USER`: MongoDB username (if authentication is enabled)
- `MONGO_PASSWORD`: MongoDB password (if authentication is enabled)

#### 2.5 Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 2.6 Create Superuser
```bash
python manage.py createsuperuser
```

#### 2.7 Start Django Development Server
```bash
python manage.py runserver
```

Backend will be available at: http://localhost:8000

### Step 3: Frontend Setup

#### 3.1 Navigate to Frontend Directory
```bash
cd ../frontend
```

#### 3.2 Install Dependencies
```bash
npm install
```

#### 3.3 Install Additional Packages
```bash
npm install axios react-router-dom @reduxjs/toolkit react-redux
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

#### 3.4 Configure Environment Variables
```bash
cp .env.example .env.local
```

Edit `.env.local`:
```
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_NAME=Aarongora
```

#### 3.5 Start React Development Server
```bash
npm start
```

Frontend will be available at: http://localhost:3000

### Step 4: MongoDB Setup

#### 4.1 Install MongoDB
**macOS:**
```bash
brew tap mongodb/brew
brew install mongodb-community@6.0
```

**Ubuntu/Debian:**
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
```

**Windows:**
Download from https://www.mongodb.com/try/download/community

#### 4.2 Start MongoDB
**macOS:**
```bash
brew services start mongodb-community@6.0
```

**Linux:**
```bash
sudo systemctl start mongod
```

**Windows:**
```bash
net start MongoDB
```

#### 4.3 Verify MongoDB is Running
```bash
mongosh
```

### Step 5: Access the Applications

- **Frontend (User/Seller)**: http://localhost:3000
- **Backend API**: http://localhost:8000/api
- **Django Admin Panel**: http://localhost:8000/admin

## Default User Roles

When you create users through registration or admin:

### Admin
- Full access to all features
- User management
- Product approval
- Platform analytics
- Email: (created via createsuperuser)

### Seller
- Create and manage products
- View own sales
- Manage orders for their products
- Store profile management

### Customer
- Browse products
- Add to cart
- Place orders
- Leave reviews
- Manage wishlist

## API Endpoints

### Authentication
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh JWT token
- `POST /api/users/register/` - Register new user

### Users
- `GET/PUT /api/users/profile/` - User profile
- `GET /api/users/` - List users (Admin)

### Products
- `GET /api/products/` - List products
- `GET /api/products/:id/` - Product details
- `POST /api/products/` - Create product (Seller)
- `PUT /api/products/:id/` - Update product
- `DELETE /api/products/:id/` - Delete product

### Cart
- `GET /api/cart/` - Get user cart
- `POST /api/cart/add/` - Add to cart
- `PUT /api/cart/:id/` - Update cart item
- `DELETE /api/cart/:id/` - Remove from cart

### Orders
- `GET /api/orders/` - List orders
- `POST /api/orders/` - Create order
- `GET /api/orders/:id/` - Order details
- `PUT /api/orders/:id/` - Update order status

## Development Tips

### Running Both Servers
Open two terminals:

**Terminal 1 (Backend):**
```bash
cd backend
source venv/bin/activate
python manage.py runserver
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm start
```

### Common Issues

#### Issue: MongoDB Connection Error
**Solution**: Ensure MongoDB is running:
```bash
# macOS
brew services list | grep mongodb

# Linux
sudo systemctl status mongod
```

#### Issue: Port Already in Use
**Solution**: Kill the process using the port:
```bash
# Find process using port 8000
lsof -ti:8000 | xargs kill -9

# Find process using port 3000
lsof -ti:3000 | xargs kill -9
```

#### Issue: ModuleNotFoundError in Django
**Solution**: Ensure virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

#### Issue: React build errors
**Solution**: Delete node_modules and reinstall:
```bash
rm -rf node_modules package-lock.json
npm install
```

## Testing the Setup

### Test Backend
```bash
curl http://localhost:8000/api/token/
```

### Test Frontend
Open browser to http://localhost:3000

### Test MongoDB
```bash
mongosh
use aarongora_db
db.users.find()
```

## Next Steps

1. Customize the frontend theme and branding
2. Add product categories and initial products
3. Configure payment gateway integration
4. Set up email notifications
5. Configure production settings for deployment

## Support

For issues or questions:
- Check the documentation in `/docs`
- Review Django logs in console
- Check browser console for frontend errors
- Review MongoDB logs

---

**Happy Coding! 🚀**

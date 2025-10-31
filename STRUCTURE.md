# Aarongora Project Structure

## Complete Directory Layout

```
Aarongora/
├── README.md                      # Main project documentation
├── SETUP.md                       # Setup and installation guide
├── .gitignore                     # Git ignore rules
│
├── backend/                       # Django Backend
│   ├── config/                    # Project configuration
│   │   ├── __init__.py
│   │   ├── settings.py           # Django settings with MongoDB config
│   │   ├── urls.py               # Main URL routing
│   │   ├── wsgi.py              # WSGI configuration
│   │   └── asgi.py              # ASGI configuration
│   │
│   ├── users/                     # User management app
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── models.py             # Custom User model (Admin, Seller, Customer)
│   │   ├── serializers.py        # User serializers
│   │   ├── views.py              # User views and authentication
│   │   ├── admin.py              # Django admin configuration
│   │   ├── urls.py               # User endpoints
│   │   └── tests.py
│   │
│   ├── products/                  # Product management app
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── models.py             # Product, Category, Review, Wishlist models
│   │   ├── serializers.py        # Product serializers
│   │   ├── views.py              # Product CRUD operations
│   │   ├── admin.py              # Product admin
│   │   ├── urls.py               # Product endpoints
│   │   └── tests.py
│   │
│   ├── cart/                      # Shopping cart app
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── models.py             # Cart and CartItem models
│   │   ├── serializers.py        # Cart serializers
│   │   ├── views.py              # Cart operations
│   │   ├── admin.py
│   │   ├── urls.py               # Cart endpoints
│   │   └── tests.py
│   │
│   ├── orders/                    # Order management app
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── models.py             # Order and OrderItem models
│   │   ├── serializers.py        # Order serializers
│   │   ├── views.py              # Order operations
│   │   ├── admin.py
│   │   ├── urls.py               # Order endpoints
│   │   └── tests.py
│   │
│   ├── media/                     # User uploaded files
│   │   ├── profiles/             # User profile images
│   │   ├── stores/               # Seller store logos
│   │   ├── products/             # Product images
│   │   ├── categories/           # Category images
│   │   └── orders/               # Order related images
│   │
│   ├── staticfiles/              # Collected static files
│   ├── venv/                     # Python virtual environment
│   ├── manage.py                 # Django management script
│   ├── requirements.txt          # Python dependencies
│   ├── .env.example             # Environment variables template
│   └── .env                     # Environment variables (not in git)
│
└── frontend/                     # React Frontend
    ├── public/
    │   ├── index.html
    │   ├── favicon.ico
    │   └── images/              # Stock images for demo
    │
    ├── src/
    │   ├── components/          # Reusable components
    │   │   ├── common/          # Common UI components
    │   │   │   ├── Header.jsx
    │   │   │   ├── Footer.jsx
    │   │   │   ├── Sidebar.jsx
    │   │   │   ├── Navbar.jsx
    │   │   │   ├── Button.jsx
    │   │   │   ├── Card.jsx
    │   │   │   ├── Modal.jsx
    │   │   │   ├── Input.jsx
    │   │   │   ├── Loader.jsx
    │   │   │   └── Alert.jsx
    │   │   │
    │   │   ├── product/         # Product components
    │   │   │   ├── ProductCard.jsx
    │   │   │   ├── ProductList.jsx
    │   │   │   ├── ProductDetail.jsx
    │   │   │   ├── ProductFilters.jsx
    │   │   │   └── ProductSearch.jsx
    │   │   │
    │   │   ├── cart/            # Cart components
    │   │   │   ├── CartItem.jsx
    │   │   │   ├── CartSummary.jsx
    │   │   │   └── CartDrawer.jsx
    │   │   │
    │   │   └── order/           # Order components
    │   │       ├── OrderCard.jsx
    │   │       ├── OrderDetail.jsx
    │   │       └── OrderTracking.jsx
    │   │
    │   ├── pages/               # Page components
    │   │   ├── Home.jsx                 # Landing page
    │   │   ├── Login.jsx                # Login page
    │   │   ├── Register.jsx             # Registration page
    │   │   ├── Products.jsx             # Product listing page
    │   │   ├── ProductDetail.jsx        # Product detail page
    │   │   ├── Cart.jsx                 # Shopping cart page
    │   │   ├── Checkout.jsx             # Checkout page
    │   │   ├── Profile.jsx              # User profile
    │   │   ├── Orders.jsx               # Order history
    │   │   │
    │   │   ├── admin/                   # Admin pages
    │   │   │   ├── Dashboard.jsx
    │   │   │   ├── Users.jsx
    │   │   │   ├── Products.jsx
    │   │   │   ├── Orders.jsx
    │   │   │   ├── Analytics.jsx
    │   │   │   └── Settings.jsx
    │   │   │
    │   │   ├── seller/                  # Seller pages
    │   │   │   ├── Dashboard.jsx
    │   │   │   ├── MyProducts.jsx
    │   │   │   ├── AddProduct.jsx
    │   │   │   ├── EditProduct.jsx
    │   │   │   ├── Orders.jsx
    │   │   │   ├── Analytics.jsx
    │   │   │   └── StoreSettings.jsx
    │   │   │
    │   │   └── NotFound.jsx             # 404 page
    │   │
    │   ├── services/            # API services
    │   │   ├── api.js          # Axios instance configuration
    │   │   ├── authService.js  # Authentication APIs
    │   │   ├── userService.js  # User APIs
    │   │   ├── productService.js # Product APIs
    │   │   ├── cartService.js  # Cart APIs
    │   │   └── orderService.js # Order APIs
    │   │
    │   ├── store/              # Redux store
    │   │   ├── index.js        # Store configuration
    │   │   ├── slices/
    │   │   │   ├── authSlice.js
    │   │   │   ├── productSlice.js
    │   │   │   ├── cartSlice.js
    │   │   │   └── orderSlice.js
    │   │   └── hooks.js        # Custom Redux hooks
    │   │
    │   ├── utils/              # Utility functions
    │   │   ├── constants.js    # App constants
    │   │   ├── helpers.js      # Helper functions
    │   │   ├── validators.js   # Form validators
    │   │   └── formatters.js   # Data formatters
    │   │
    │   ├── hooks/              # Custom React hooks
    │   │   ├── useAuth.js
    │   │   ├── useCart.js
    │   │   └── useDebounce.js
    │   │
    │   ├── styles/             # Global styles
    │   │   ├── index.css       # Main styles with Tailwind
    │   │   └── variables.css   # CSS variables
    │   │
    │   ├── routes/             # Route configuration
    │   │   ├── PrivateRoute.jsx
    │   │   ├── AdminRoute.jsx
    │   │   ├── SellerRoute.jsx
    │   │   └── index.jsx
    │   │
    │   ├── App.jsx             # Main App component
    │   ├── index.js            # Entry point
    │   └── setupTests.js       # Test configuration
    │
    ├── node_modules/           # Node dependencies
    ├── package.json            # Node package config
    ├── package-lock.json
    ├── tailwind.config.js      # Tailwind configuration
    ├── postcss.config.js       # PostCSS configuration
    ├── .env.example           # Environment template
    └── .env.local             # Environment variables (not in git)
```

## Technology Stack

### Backend
- **Django 4.2.7**: Web framework
- **Django REST Framework 3.14.0**: REST API
- **Djongo 1.3.6**: MongoDB ORM for Django
- **PyMongo 3.12.3**: MongoDB driver
- **django-cors-headers**: CORS handling
- **djangorestframework-simplejwt**: JWT authentication
- **python-decouple**: Environment variable management
- **Pillow**: Image handling

### Frontend
- **React 18.x**: UI library
- **React Router DOM 6.x**: Routing
- **Redux Toolkit**: State management
- **Axios**: HTTP client
- **Tailwind CSS**: Styling framework
- **React Icons**: Icon library

### Database
- **MongoDB 6.0+**: NoSQL database

## Key Features by Role

### Admin Panel Features
- Dashboard with analytics
- User management (view, edit, delete, activate/deactivate)
- Seller verification
- Product approval system
- Order monitoring
- Platform statistics
- Settings management

### Seller Panel Features
- Seller dashboard with sales metrics
- Product management (CRUD operations)
- Inventory tracking
- Order management for seller's products
- Sales analytics
- Store profile customization
- Product image management

### User Panel Features
- Product browsing with filters and search
- Product categories
- Product details with reviews
- Shopping cart with real-time updates
- Wishlist functionality
- Secure checkout process
- Order history and tracking
- User profile management
- Review and rating system

## API Structure

### Authentication Endpoints
```
POST   /api/token/                 # Login (get JWT tokens)
POST   /api/token/refresh/         # Refresh access token
POST   /api/token/verify/          # Verify token
POST   /api/users/register/        # Register new user
```

### User Endpoints
```
GET    /api/users/profile/         # Get user profile
PUT    /api/users/profile/         # Update profile
GET    /api/users/                 # List users (Admin)
POST   /api/users/{id}/verify_seller/  # Verify seller (Admin)
POST   /api/users/{id}/activate/   # Activate user (Admin)
POST   /api/users/{id}/deactivate/ # Deactivate user (Admin)
```

### Product Endpoints
```
GET    /api/products/              # List products (with filters)
POST   /api/products/              # Create product (Seller)
GET    /api/products/{id}/         # Product details
PUT    /api/products/{id}/         # Update product (Seller/Admin)
DELETE /api/products/{id}/         # Delete product (Seller/Admin)
GET    /api/products/categories/   # List categories
POST   /api/products/{id}/review/  # Add review
GET    /api/products/wishlist/     # Get wishlist
POST   /api/products/wishlist/     # Add to wishlist
```

### Cart Endpoints
```
GET    /api/cart/                  # Get cart
POST   /api/cart/add/              # Add to cart
PUT    /api/cart/{id}/             # Update cart item
DELETE /api/cart/{id}/             # Remove from cart
DELETE /api/cart/clear/            # Clear cart
```

### Order Endpoints
```
GET    /api/orders/                # List orders
POST   /api/orders/                # Create order
GET    /api/orders/{id}/           # Order details
PUT    /api/orders/{id}/           # Update order (Admin/Seller)
GET    /api/orders/{id}/tracking/  # Get tracking info
```

## Database Schema (MongoDB Collections)

### users
- Authentication and profile information
- Role-based fields (admin/seller/customer)
- Seller-specific fields

### products
- Product information
- Pricing and inventory
- SEO fields
- Status (draft/pending/approved/rejected)

### categories
- Product categories
- Hierarchical structure support

### product_images
- Additional product images
- Image metadata

### reviews
- Product reviews and ratings
- Verified purchase indicator

### carts
- User shopping carts
- Cart items with quantities

### orders
- Order information
- Shipping details
- Payment status

### order_items
- Individual order items
- Seller assignment
- Item status

### wishlist
- User wishlists
- Product references

## Environment Variables

### Backend (.env)
```
SECRET_KEY=                        # Django secret key
DEBUG=True                         # Debug mode
ALLOWED_HOSTS=localhost,127.0.0.1

MONGO_DB_NAME=aarongora_db
MONGO_HOST=localhost
MONGO_PORT=27017
MONGO_USER=
MONGO_PASSWORD=

JWT_SECRET_KEY=
JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440

CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)
```
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_NAME=Aarongora
```

## Development Workflow

1. **Start MongoDB**: Ensure MongoDB is running
2. **Start Backend**: Run Django development server
3. **Start Frontend**: Run React development server
4. **Test**: Access frontend at http://localhost:3000

## Production Deployment Considerations

1. **Backend**:
   - Set DEBUG=False
   - Configure proper SECRET_KEY
   - Set up production MongoDB instance
   - Configure HTTPS
   - Set up static/media file serving (AWS S3, etc.)

2. **Frontend**:
   - Build optimized production bundle
   - Configure CDN for assets
   - Set up proper API URLs

3. **Database**:
   - MongoDB Atlas or self-hosted
   - Regular backups
   - Proper indexing

4. **Security**:
   - HTTPS everywhere
   - Proper CORS configuration
   - Rate limiting
   - Input validation

---

This structure provides a scalable, maintainable foundation for the Aarongora e-commerce platform.

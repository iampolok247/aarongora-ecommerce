# Aarongora E-Commerce Platform

A modern, full-stack e-commerce platform with separate panels for Admin, Sellers, and Users.

## 🚀 Features

### Admin Panel
- User management (customers, sellers, admins)
- Product approval and management
- Order monitoring and analytics
- Sales reports and statistics
- Platform settings and configuration

### Seller Panel
- Product listing management
- Inventory tracking
- Order management
- Sales analytics
- Profile and store settings

### User Panel
- Product browsing and search
- Shopping cart functionality
- Secure checkout process
- Order history and tracking
- User profile management
- Wishlist functionality

## 🛠️ Technology Stack

### Backend
- **Framework**: Django 4.x
- **Database**: MongoDB
- **API**: Django REST Framework
- **Authentication**: JWT (JSON Web Tokens)

### Frontend
- **Framework**: React 18.x
- **Styling**: Tailwind CSS
- **State Management**: Redux Toolkit
- **HTTP Client**: Axios
- **Routing**: React Router v6

## 📋 Prerequisites

- Python 3.10+
- Node.js 18+
- MongoDB 6.0+
- Git

## ⚡ Quick Start

### Option 1: Use the Quick Start Script (Recommended)
```bash
# Clone the repository
git clone <your-repo-url>
cd Aarongora

# Run the quick start script
chmod +x quickstart.sh
./quickstart.sh
```

### Option 2: Manual Setup
See [SETUP.md](./SETUP.md) for detailed manual installation instructions.

## 🔧 Installation & Setup

### Backend Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd Aarongora
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your MongoDB credentials and other settings
```

5. Run migrations and start server:
```bash
python manage.py migrate
python manage.py runserver
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
cp .env.example .env.local
# Edit .env.local with API endpoint
```

4. Start development server:
```bash
npm start
```

## 📱 Mobile Responsive

The platform is fully responsive and optimized for:
- Desktop (1920px+)
- Laptop (1024px - 1919px)
- Tablet (768px - 1023px)
- Mobile (320px - 767px)

## 🔒 Security Features

- JWT-based authentication
- Role-based access control (RBAC)
- Password hashing with bcrypt
- CORS configuration
- SQL injection prevention
- XSS protection

## 📦 Project Structure

```
Aarongora/
├── backend/              # Django backend
│   ├── config/          # Project settings
│   ├── apps/            # Django apps
│   │   ├── users/       # User management
│   │   ├── products/    # Product management
│   │   ├── orders/      # Order management
│   │   └── payments/    # Payment processing
│   ├── manage.py
│   └── requirements.txt
├── frontend/            # React frontend
│   ├── public/
│   ├── src/
│   │   ├── components/  # Reusable components
│   │   ├── pages/       # Page components
│   │   ├── services/    # API services
│   │   ├── store/       # Redux store
│   │   └── utils/       # Utility functions
│   └── package.json
└── README.md
```

## 🚦 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `POST /api/auth/refresh` - Refresh token

### Products
- `GET /api/products` - List all products
- `GET /api/products/:id` - Get product details
- `POST /api/products` - Create product (Seller/Admin)
- `PUT /api/products/:id` - Update product
- `DELETE /api/products/:id` - Delete product

### Orders
- `GET /api/orders` - List user orders
- `POST /api/orders` - Create order
- `GET /api/orders/:id` - Get order details
- `PUT /api/orders/:id` - Update order status

## 👥 User Roles

1. **Admin**: Full platform access and management
2. **Seller**: Product and order management for their store
3. **Customer**: Browse, purchase, and manage orders

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 📧 Contact

For any queries, please reach out to the development team.

---

**Version**: 1.0.0  
**Last Updated**: October 2025

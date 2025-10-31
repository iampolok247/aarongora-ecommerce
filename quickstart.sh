#!/bin/bash

# Aarongora Quick Start Script
# This script helps you get the application running quickly

echo "🚀 Welcome to Aarongora E-Commerce Platform Setup"
echo "=================================================="
echo ""

# Check if MongoDB is running
echo "📦 Checking MongoDB status..."
if command -v mongosh &> /dev/null; then
    if mongosh --eval "db.version()" --quiet &> /dev/null; then
        echo "✅ MongoDB is running"
    else
        echo "❌ MongoDB is not running. Please start MongoDB first:"
        echo "   macOS: brew services start mongodb-community@6.0"
        echo "   Linux: sudo systemctl start mongod"
        exit 1
    fi
else
    echo "⚠️  MongoDB shell (mongosh) not found. Please install MongoDB"
    exit 1
fi

echo ""
echo "🔧 Setting up Backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install dependencies
echo "Installing Python dependencies..."
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1

# Copy .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit backend/.env with your configuration"
fi

# Run migrations
echo "Running database migrations..."
python manage.py makemigrations
python manage.py migrate

echo "✅ Backend setup complete!"
echo ""

# Frontend setup
echo "🎨 Setting up Frontend..."
cd ../frontend

# Install npm dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install > /dev/null 2>&1
fi

# Copy .env file if it doesn't exist
if [ ! -f ".env.local" ]; then
    echo "Creating .env.local file..."
    cp .env.example .env.local
fi

echo "✅ Frontend setup complete!"
echo ""

echo "=================================================="
echo "✨ Setup Complete! ✨"
echo "=================================================="
echo ""
echo "To start the application:"
echo ""
echo "1. Start Backend (Terminal 1):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python manage.py runserver"
echo ""
echo "2. Start Frontend (Terminal 2):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "📱 Frontend will be available at: http://localhost:3000"
echo "🔧 Backend API will be available at: http://localhost:8000"
echo "👨‍💼 Django Admin will be available at: http://localhost:8000/admin"
echo ""
echo "Don't forget to create a superuser:"
echo "   cd backend && source venv/bin/activate"
echo "   python manage.py createsuperuser"
echo ""
echo "Happy coding! 🎉"

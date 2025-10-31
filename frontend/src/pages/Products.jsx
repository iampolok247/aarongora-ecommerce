import React from 'react';
import { Link } from 'react-router-dom';

const Products = () => {
  // Placeholder product data
  const products = [
    { id: 1, name: 'Product 1', price: 29.99, image: 'https://via.placeholder.com/300' },
    { id: 2, name: 'Product 2', price: 39.99, image: 'https://via.placeholder.com/300' },
    { id: 3, name: 'Product 3', price: 49.99, image: 'https://via.placeholder.com/300' },
    { id: 4, name: 'Product 4', price: 59.99, image: 'https://via.placeholder.com/300' },
    { id: 5, name: 'Product 5', price: 69.99, image: 'https://via.placeholder.com/300' },
    { id: 6, name: 'Product 6', price: 79.99, image: 'https://via.placeholder.com/300' },
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navbar */}
      <nav className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <Link to="/" className="text-2xl font-bold text-primary-600">
                Aarongora
              </Link>
            </div>
            <div className="flex items-center space-x-4">
              <Link to="/cart" className="text-gray-700 hover:text-primary-600">
                Cart
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Products Grid */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-3xl font-bold mb-8">All Products</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {products.map((product) => (
            <Link
              key={product.id}
              to={`/products/${product.id}`}
              className="bg-white rounded-lg shadow hover:shadow-lg transition-shadow"
            >
              <img
                src={product.image}
                alt={product.name}
                className="w-full h-64 object-cover rounded-t-lg"
              />
              <div className="p-4">
                <h3 className="text-lg font-semibold mb-2">{product.name}</h3>
                <p className="text-2xl font-bold text-primary-600">
                  ${product.price}
                </p>
                <button className="mt-4 w-full bg-primary-600 text-white py-2 rounded-lg hover:bg-primary-700">
                  Add to Cart
                </button>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Products;

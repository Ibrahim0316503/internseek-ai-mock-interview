import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Home, BarChart3, User } from 'lucide-react';

const Navigation = ({ userId }) => {
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="bg-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <Link to="/" className="flex items-center space-x-2">
            <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center">
              <span className="text-white font-bold text-xl">AI</span>
            </div>
            <span className="text-xl font-bold text-gray-800">Mock Interview</span>
          </Link>

          <div className="flex space-x-6">
            <Link
              to="/"
              className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition ${
                isActive('/') 
                  ? 'bg-blue-500 text-white' 
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              <Home size={20} />
              <span>Home</span>
            </Link>

            <Link
              to="/dashboard"
              className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition ${
                isActive('/dashboard') 
                  ? 'bg-blue-500 text-white' 
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              <BarChart3 size={20} />
              <span>Dashboard</span>
            </Link>

            <div className="flex items-center space-x-2 px-4 py-2 text-gray-600">
              <User size={20} />
              <span className="text-sm">{userId.split('_')[1]}</span>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navigation;

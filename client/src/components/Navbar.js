import React from 'react';
import { useAuth } from '../context/AuthProvider';

const Navbar = () => {
  const { user, logout } = useAuth();

  return (
    <nav className="glass-card neon-border backdrop-blur-xl sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <h1 className="text-xl font-bold gradient-text neon-text">
              AI Support Chatbot
            </h1>
          </div>
          
          <div className="flex items-center space-x-4">
            {user ? (
              <>
                <span className="text-gray-200">Welcome, {user.name}</span>
                <button
                  onClick={logout}
                  className="bg-gradient-to-r from-red-500 to-pink-500 hover-3d text-white px-4 py-2 rounded-md text-sm font-medium glow"
                >
                  Logout
                </button>
              </>
            ) : (
              <div className="space-x-2">
                <a
                  href="/login"
                  className="text-gray-200 hover:text-cyan-400 px-3 py-2 rounded-md text-sm font-medium transition-colors"
                >
                  Login
                </a>
                <a
                  href="/register"
                  className="bg-gradient-to-r from-cyan-500 to-purple-500 hover-3d text-white px-4 py-2 rounded-md text-sm font-medium glow"
                >
                  Sign Up
                </a>
              </div>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
import React, { useState } from 'react';
import { useRouter } from 'next/router';
import { useAuth } from '../context/AuthProvider';

export default function Register() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: ''
  });
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const { register } = useAuth();
  const router = useRouter();

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    // Validate passwords match
    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match');
      setIsLoading(false);
      return;
    }

    try {
      await register({
        name: formData.name,
        email: formData.email,
        password: formData.password
      });
      router.push('/');
    } catch (error) {
      setError(error.message || 'Registration failed. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center relative">
      {/* Floating geometric shapes */}
      <div className="absolute top-20 left-20 w-16 h-16 border-2 border-cyan-400 rotate-45 floating opacity-30"></div>
      <div className="absolute top-40 right-32 w-12 h-12 border-2 border-purple-400 rounded-full floating opacity-20" style={{animationDelay: '2s'}}></div>
      <div className="absolute bottom-32 left-40 w-20 h-20 border-2 border-pink-400 rotate-12 floating opacity-25" style={{animationDelay: '4s'}}></div>

      <div className="max-w-md w-full glass-card neon-border p-8 hover-3d">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold gradient-text neon-text mb-4">Sign Up</h2>
          <p className="text-gray-300">Create your AI Support account</p>
        </div>

        {error && (
          <div className="glass-card border border-red-400 text-red-300 px-4 py-3 rounded mb-4 glow">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="transform transition-all duration-300 hover:scale-105">
            <label htmlFor="name" className="block text-sm font-medium text-gray-200 mb-2">
              <span className="gradient-text">👤 Full Name</span>
            </label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 glass-card text-gray-200 placeholder-gray-400 rounded-lg focus:outline-none focus:ring-2 focus:ring-cyan-400 neon-border transition-all duration-300"
              placeholder="Enter your full name"
              minLength="2"
            />
            <p className="text-xs text-gray-400 mt-1">✨ Your display name in the chat</p>
          </div>

          <div className="transform transition-all duration-300 hover:scale-105">
            <label htmlFor="email" className="block text-sm font-medium text-gray-200 mb-2">
              <span className="gradient-text">📧 Email Address</span>
            </label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 glass-card text-gray-200 placeholder-gray-400 rounded-lg focus:outline-none focus:ring-2 focus:ring-cyan-400 neon-border transition-all duration-300"
              placeholder="Enter your email address"
            />
            <p className="text-xs text-gray-400 mt-1">🔐 Used for login and account recovery</p>
          </div>

          <div className="transform transition-all duration-300 hover:scale-105">
            <label htmlFor="password" className="block text-sm font-medium text-gray-200 mb-2">
              <span className="gradient-text">🔒 Password</span>
            </label>
            <input
              type="password"
              id="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 glass-card text-gray-200 placeholder-gray-400 rounded-lg focus:outline-none focus:ring-2 focus:ring-cyan-400 neon-border transition-all duration-300"
              placeholder="Create a strong password"
              minLength="6"
            />
            <p className="text-xs text-gray-400 mt-1">🛡️ Minimum 6 characters for security</p>
          </div>

          <div className="transform transition-all duration-300 hover:scale-105">
            <label htmlFor="confirmPassword" className="block text-sm font-medium text-gray-200 mb-2">
              <span className="gradient-text">🔑 Confirm Password</span>
            </label>
            <input
              type="password"
              id="confirmPassword"
              name="confirmPassword"
              value={formData.confirmPassword}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 glass-card text-gray-200 placeholder-gray-400 rounded-lg focus:outline-none focus:ring-2 focus:ring-cyan-400 neon-border transition-all duration-300"
              placeholder="Confirm your password"
            />
            <p className="text-xs text-gray-400 mt-1">✅ Must match the password above</p>
          </div>

          <div className="space-y-4">
            <button
              type="submit"
              disabled={isLoading}
              className="w-full flex justify-center items-center py-4 px-6 rounded-lg text-base font-semibold text-white bg-gradient-to-r from-cyan-500 via-purple-500 to-pink-500 hover-3d focus:outline-none focus:ring-2 focus:ring-cyan-400 disabled:opacity-50 glow transform transition-all duration-300 hover:scale-105"
            >
              {isLoading ? (
                <>
                  <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-3"></div>
                  Creating Your Account...
                </>
              ) : (
                <>
                  🚀 Create Account
                </>
              )}
            </button>
            
            <div className="text-center">
              <p className="text-xs text-gray-400">
                🔒 Your data is encrypted and secure
              </p>
            </div>
          </div>
        </form>

        <div className="mt-8 text-center">
          <div className="relative">
            <div className="absolute inset-0 flex items-center">
              <div className="w-full border-t border-gray-600"></div>
            </div>
            <div className="relative flex justify-center text-sm">
              <span className="px-2 glass-card text-gray-400">Already have an account?</span>
            </div>
          </div>
          
          <div className="mt-4">
            <a 
              href="/login" 
              className="inline-flex items-center px-4 py-2 rounded-lg gradient-text hover:text-cyan-400 font-medium transition-all duration-300 hover:scale-105 glass-card neon-border"
            >
              🔑 Sign in here
            </a>
          </div>
        </div>
      </div>
    </div>
  );
}
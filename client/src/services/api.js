import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle token expiration and errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Handle network errors
    if (!error.response) {
      console.error('Network error:', error.message);
      return Promise.reject({
        message: 'Network connection error. Please check if the server is running.',
        details: error.message
      });
    }
    
    // Handle authentication errors
    if (error.response?.status === 401) {
      if (typeof window !== 'undefined') {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
      }
    }
    
    // Handle other HTTP errors
    const errorMessage = error.response?.data?.detail || error.response?.data?.message || error.message;
    return Promise.reject({
      message: errorMessage,
      status: error.response?.status,
      details: error.response?.data
    });
  }
);

// Auth API calls
export const login = async (email, password) => {
  const response = await api.post('/api/auth/login', { email, password });
  return response.data;
};

export const register = async (userData) => {
  const response = await api.post('/api/auth/register', userData);
  return response.data;
};

export const refreshToken = async () => {
  const response = await api.post('/api/auth/refresh');
  return response.data;
};

// Chat API calls
export const sendMessage = async (message) => {
  const response = await api.post('/api/chat/message', { message });
  return response.data;
};

export const getChatHistory = async () => {
  const response = await api.get('/api/chat/history');
  return response.data;
};

// User API calls
export const getUserProfile = async () => {
  const response = await api.get('/api/user/profile');
  return response.data;
};

export const updateUserProfile = async (userData) => {
  const response = await api.put('/api/user/profile', userData);
  return response.data;
};

export default api;
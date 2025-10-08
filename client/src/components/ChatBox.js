import React, { useState, useEffect, useRef } from 'react';
import { sendMessage } from '../services/api';
import { useAuth } from '../context/AuthProvider';

const ChatBox = () => {
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);
  const { user } = useAuth();

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!inputMessage.trim() || isLoading) return;

    const userMessage = { 
      id: Date.now(), 
      text: inputMessage, 
      sender: 'user', 
      timestamp: new Date() 
    };
    
    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);

    try {
      const response = await sendMessage(inputMessage);
      const aiMessage = {
        id: Date.now() + 1,
        text: response.data?.response || response.response || 'I received your message!',
        sender: 'ai',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, aiMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      let errorText = 'Sorry, I encountered an error. Please try again.';
      
      if (error.message?.includes('Network connection error')) {
        errorText = '🔌 Connection issue detected. Please check if the server is running and try again.';
      } else if (error.message?.includes('401')) {
        errorText = '🔐 Please log in to continue chatting.';
      } else if (error.message) {
        errorText = `❌ ${error.message}`;
      }
      
      const errorMessage = {
        id: Date.now() + 1,
        text: errorText,
        sender: 'ai',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full glass-card neon-border">
      <div className="bg-gradient-to-r from-cyan-600 via-purple-600 to-pink-600 text-white p-4 rounded-t-lg">
        <h3 className="text-lg font-semibold neon-text">AI Support Assistant</h3>
        <p className="text-sm opacity-90">How can I help you today?</p>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.length === 0 && (
          <div className="text-center text-gray-300 mt-8">
            <p className="gradient-text">Start a conversation with our AI assistant!</p>
          </div>
        )}
        
        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg glow ${
                message.sender === 'user'
                  ? 'bg-gradient-to-r from-cyan-500 to-blue-500 text-white'
                  : 'glass-card text-gray-200 border border-purple-400'
              }`}
            >
              <p className="text-sm">{message.text}</p>
              <p className="text-xs opacity-75 mt-1">
                {message.timestamp.toLocaleTimeString()}
              </p>
            </div>
          </div>
        ))}
        
        {isLoading && (
          <div className="flex justify-start">
            <div className="glass-card text-gray-200 px-4 py-2 rounded-lg border border-cyan-400">
              <div className="flex space-x-1">
                <div className="w-2 h-2 bg-cyan-400 rounded-full pulse"></div>
                <div className="w-2 h-2 bg-purple-400 rounded-full pulse" style={{animationDelay: '0.2s'}}></div>
                <div className="w-2 h-2 bg-pink-400 rounded-full pulse" style={{animationDelay: '0.4s'}}></div>
              </div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>
      
      <form onSubmit={handleSendMessage} className="p-4 border-t border-gray-600">
        <div className="flex space-x-2">
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            placeholder="Type your message..."
            className="flex-1 px-3 py-2 glass-card text-gray-200 placeholder-gray-400 rounded-md focus:outline-none focus:ring-2 focus:ring-cyan-400 neon-border"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading || !inputMessage.trim()}
            className="px-4 py-2 bg-gradient-to-r from-cyan-500 to-purple-500 text-white rounded-md hover-3d focus:outline-none focus:ring-2 focus:ring-cyan-400 disabled:opacity-50 disabled:cursor-not-allowed glow"
          >
            Send
          </button>
        </div>
      </form>
    </div>
  );
};

export default ChatBox;
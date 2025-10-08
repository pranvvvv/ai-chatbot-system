import React from 'react';
import Navbar from '../components/Navbar';
import ChatBox from '../components/ChatBox';

export default function Home() {
  return (
    <div className="min-h-screen relative">
      <Navbar />
      
      {/* Hero Section */}
      <div className="relative py-20 px-4">
        <div className="max-w-6xl mx-auto text-center">
          <h1 className="text-6xl font-bold mb-6 gradient-text neon-text">
            AI Support Assistant
          </h1>
          <p className="text-xl text-gray-300 mb-12 max-w-2xl mx-auto">
            Experience the future of customer support with our AI-powered assistant
          </p>
          
          {/* Floating geometric shapes */}
          <div className="absolute top-10 left-10 w-20 h-20 border-2 border-cyan-400 rotate-45 floating opacity-30"></div>
          <div className="absolute top-32 right-20 w-16 h-16 border-2 border-purple-400 rounded-full floating opacity-20" style={{animationDelay: '2s'}}></div>
          <div className="absolute bottom-20 left-32 w-12 h-12 border-2 border-yellow-400 rotate-12 floating opacity-25" style={{animationDelay: '4s'}}></div>
        </div>
      </div>

      {/* Main Chat Section */}
      <main className="container mx-auto px-4 pb-20">
        <div className="max-w-5xl mx-auto">
          <div className="glass-card neon-border p-8 mb-12 hover-3d">
            <div className="h-96">
              <ChatBox />
            </div>
          </div>
          
          {/* Features Section */}
          <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="glass-card hover-3d p-6 neon-border">
              <h3 className="text-lg font-semibold gradient-text mb-2">
                24/7 Support
              </h3>
              <p className="text-gray-300">
                Our AI assistant is available round the clock to help you with your queries.
              </p>
            </div>
            
            <div className="glass-card hover-3d p-6 neon-border">
              <h3 className="text-lg font-semibold gradient-text mb-2">
                Instant Responses
              </h3>
              <p className="text-gray-300">
                Get immediate answers to your questions without waiting in queues.
              </p>
            </div>
            
            <div className="glass-card hover-3d p-6 neon-border">
              <h3 className="text-lg font-semibold gradient-text mb-2">
                Smart Solutions
              </h3>
              <p className="text-gray-300">
                Powered by advanced AI to provide accurate and helpful solutions.
              </p>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
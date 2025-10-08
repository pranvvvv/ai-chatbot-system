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
            <div className="h-[500px]">
              <ChatBox />
            </div>
          </div>
          
          {/* Feature Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="glass-card p-8 hover-3d group">
              <div className="text-center">
                <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-gradient-to-r from-cyan-400 to-blue-500 flex items-center justify-center pulse-glow">
                  <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-white mb-3 group-hover:text-cyan-400 transition-colors">
                  24/7 Support
                </h3>
                <p className="text-gray-300">
                  Our AI assistant is available round the clock to help you with your queries.
                </p>
              </div>
            </div>
            
            <div className="glass-card p-8 hover-3d group">
              <div className="text-center">
                <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-gradient-to-r from-purple-400 to-pink-500 flex items-center justify-center pulse-glow" style={{animationDelay: '0.5s'}}>
                  <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-white mb-3 group-hover:text-purple-400 transition-colors">
                  Instant Responses
                </h3>
                <p className="text-gray-300">
                  Get immediate answers to your questions without waiting in queues.
                </p>
              </div>
            </div>
            
            <div className="glass-card p-8 hover-3d group">
              <div className="text-center">
                <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-gradient-to-r from-yellow-400 to-orange-500 flex items-center justify-center pulse-glow" style={{animationDelay: '1s'}}>
                  <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-white mb-3 group-hover:text-yellow-400 transition-colors">
                  Smart Solutions
                </h3>
                <p className="text-gray-300">
                  Powered by advanced AI to provide accurate and helpful solutions.
                </p>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
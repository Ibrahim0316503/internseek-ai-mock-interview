import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Home from './pages/Home';
import Interview from './pages/Interview';
import Results from './pages/Results';
import Dashboard from './pages/Dashboard';
import Navigation from './components/Navigation';

function App() {
  const [userId, setUserId] = useState('');

  useEffect(() => {
    // Get or create user ID
    let storedUserId = localStorage.getItem('userId');
    if (!storedUserId) {
      storedUserId = `user_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
      localStorage.setItem('userId', storedUserId);
    }
    setUserId(storedUserId);
  }, []);

  if (!userId) {
    return <div className="flex items-center justify-center h-screen">
      <div className="text-white text-xl">Loading...</div>
    </div>;
  }

  return (
    <Router>
      <div className="min-h-screen">
        <Navigation userId={userId} />
        <Routes>
          <Route path="/" element={<Home userId={userId} />} />
          <Route path="/interview/:sessionId" element={<Interview userId={userId} />} />
          <Route path="/results/:sessionId" element={<Results userId={userId} />} />
          <Route path="/dashboard" element={<Dashboard userId={userId} />} />
          <Route path="*" element={<Navigate to="/" />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;

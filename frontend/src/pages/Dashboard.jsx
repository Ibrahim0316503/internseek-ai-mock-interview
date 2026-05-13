import React, { useState, useEffect } from 'react';
import { getDashboard } from '../services/api';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { TrendingUp, TrendingDown, Award, Target, Calendar } from 'lucide-react';

const Dashboard = ({ userId }) => {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, [userId]);

  const loadDashboard = async () => {
    try {
      const response = await getDashboard(userId);
      setDashboard(response.data);
      setLoading(false);
    } catch (err) {
      console.error('Failed to load dashboard:', err);
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-white text-xl">Loading dashboard...</div>
      </div>
    );
  }

  if (!dashboard || dashboard.total_sessions === 0) {
    return (
      <div className="container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto text-center">
          <div className="bg-white rounded-2xl shadow-2xl p-12">
            <Award size={64} className="mx-auto text-gray-400 mb-4" />
            <h2 className="text-2xl font-bold text-gray-800 mb-2">No Data Yet</h2>
            <p className="text-gray-600 mb-6">
              Complete your first interview to see your performance dashboard
            </p>
            <button
              onClick={() => window.location.href = '/'}
              className="bg-gradient-to-r from-blue-500 to-purple-600 text-white px-8 py-3 rounded-lg font-bold hover:shadow-xl transition"
            >
              Start Your First Interview
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">Performance Dashboard</h1>
          <p className="text-white opacity-90">Track your progress and identify areas for improvement</p>
        </div>

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Calendar className="text-blue-500" size={24} />
              <span className="text-3xl font-bold text-gray-800">{dashboard.total_sessions}</span>
            </div>
            <div className="text-sm text-gray-600">Total Sessions</div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Target className="text-purple-500" size={24} />
              <span className="text-3xl font-bold text-gray-800">{dashboard.total_questions}</span>
            </div>
            <div className="text-sm text-gray-600">Questions Answered</div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <Award className="text-green-500" size={24} />
              <span className="text-3xl font-bold text-gray-800">{dashboard.overall_average.toFixed(1)}</span>
            </div>
            <div className="text-sm text-gray-600">Average Score</div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="flex items-center justify-between mb-2">
              <TrendingUp className="text-yellow-500" size={24} />
              <span className="text-3xl font-bold text-gray-800">{dashboard.strong_areas.length}</span>
            </div>
            <div className="text-sm text-gray-600">Strong Skills</div>
          </div>
        </div>

        {/* Progress Trend */}
        {dashboard.progress_trend.length > 0 && (
          <div className="bg-white rounded-2xl shadow-2xl p-8 mb-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">Progress Over Time</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={dashboard.progress_trend}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis domain={[0, 10]} />
                <Tooltip />
                <Legend />
                <Line 
                  type="monotone" 
                  dataKey="score" 
                  stroke="#3b82f6" 
                  strokeWidth={3}
                  dot={{ fill: '#3b82f6', r: 6 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Skills Breakdown */}
        {dashboard.skill_breakdown.length > 0 && (
          <div className="bg-white rounded-2xl shadow-2xl p-8 mb-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">Skills Performance</h2>
            <ResponsiveContainer width="100%" height={400}>
              <BarChart data={dashboard.skill_breakdown.slice(0, 10)}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="skill" angle={-45} textAnchor="end" height={120} />
                <YAxis domain={[0, 10]} />
                <Tooltip />
                <Legend />
                <Bar dataKey="average_score" fill="#8b5cf6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Strong and Weak Areas */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
          {/* Strong Areas */}
          <div className="bg-white rounded-2xl shadow-2xl p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center">
              <TrendingUp className="mr-3 text-green-500" />
              Strong Areas
            </h2>
            {dashboard.strong_areas.length > 0 ? (
              <div className="space-y-3">
                {dashboard.strong_areas.map((skill, idx) => (
                  <div key={idx} className="flex items-center bg-green-50 p-4 rounded-lg">
                    <div className="w-8 h-8 bg-green-500 rounded-full flex items-center justify-center text-white font-bold mr-3">
                      {idx + 1}
                    </div>
                    <span className="text-green-800 font-semibold">{skill}</span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-600">Complete more interviews to identify your strengths</p>
            )}
          </div>

          {/* Weak Areas */}
          <div className="bg-white rounded-2xl shadow-2xl p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center">
              <TrendingDown className="mr-3 text-red-500" />
              Areas to Improve
            </h2>
            {dashboard.weak_areas.length > 0 ? (
              <div className="space-y-3">
                {dashboard.weak_areas.map((skill, idx) => (
                  <div key={idx} className="flex items-center bg-red-50 p-4 rounded-lg">
                    <div className="w-8 h-8 bg-red-500 rounded-full flex items-center justify-center text-white font-bold mr-3">
                      {idx + 1}
                    </div>
                    <span className="text-red-800 font-semibold">{skill}</span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-600">Great job! No weak areas identified yet</p>
            )}
          </div>
        </div>

        {/* Recent Sessions */}
        <div className="bg-white rounded-2xl shadow-2xl p-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Recent Sessions</h2>
          <div className="space-y-4">
            {dashboard.recent_sessions.map((session, idx) => (
              <div key={idx} className="border-l-4 border-blue-500 bg-gray-50 p-4 rounded flex justify-between items-center">
                <div>
                  <h3 className="font-semibold text-gray-800">{session.role}</h3>
                  <div className="text-sm text-gray-600 mt-1">
                    <span className="mr-4">Level: {session.level}</span>
                    <span className="mr-4">Questions: {session.questions}</span>
                    <span>{new Date(session.date).toLocaleDateString()}</span>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-3xl font-bold text-blue-600">{session.score}</div>
                  <div className="text-xs text-gray-600">Score</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

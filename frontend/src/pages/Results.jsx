import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getSessionSummary, getSession } from '../services/api';
import { Trophy, TrendingUp, TrendingDown, Clock, Home, BarChart3 } from 'lucide-react';

const Results = ({ userId }) => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const [summary, setSummary] = useState(null);
  const [session, setSession] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadResults();
  }, [sessionId]);

  const loadResults = async () => {
    try {
      const [summaryRes, sessionRes] = await Promise.all([
        getSessionSummary(sessionId),
        getSession(sessionId)
      ]);
      setSummary(summaryRes.data);
      setSession(sessionRes.data);
      setLoading(false);
    } catch (err) {
      console.error('Failed to load results:', err);
      navigate('/');
    }
  };

  const getGrade = (score) => {
    if (score >= 9) return { grade: 'A+', color: 'text-green-600', bg: 'bg-green-100' };
    if (score >= 8) return { grade: 'A', color: 'text-green-600', bg: 'bg-green-100' };
    if (score >= 7) return { grade: 'B', color: 'text-blue-600', bg: 'bg-blue-100' };
    if (score >= 6) return { grade: 'C', color: 'text-yellow-600', bg: 'bg-yellow-100' };
    if (score >= 5) return { grade: 'D', color: 'text-orange-600', bg: 'bg-orange-100' };
    return { grade: 'F', color: 'text-red-600', bg: 'bg-red-100' };
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}m ${secs}s`;
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-white text-xl">Loading results...</div>
      </div>
    );
  }

  const gradeInfo = getGrade(summary.average_score);

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-5xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-yellow-400 rounded-full mb-4">
            <Trophy size={40} className="text-white" />
          </div>
          <h1 className="text-4xl font-bold text-white mb-2">Interview Complete!</h1>
          <p className="text-white opacity-90">Here's how you performed</p>
        </div>

        {/* Score Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8 mb-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            {/* Overall Score */}
            <div className="text-center">
              <div className={`inline-flex items-center justify-center w-32 h-32 ${gradeInfo.bg} rounded-full mb-4`}>
                <span className={`text-5xl font-bold ${gradeInfo.color}`}>
                  {gradeInfo.grade}
                </span>
              </div>
              <div className="text-3xl font-bold text-gray-800 mb-1">
                {summary.average_score.toFixed(1)}/10
              </div>
              <div className="text-sm text-gray-600">Overall Score</div>
            </div>

            {/* Questions */}
            <div className="text-center">
              <div className="text-5xl font-bold text-blue-600 mb-2">
                {summary.completed_questions}
              </div>
              <div className="text-sm text-gray-600 mb-1">Questions Answered</div>
              <div className="text-xs text-gray-500">
                out of {summary.total_questions}
              </div>
            </div>

            {/* Time */}
            <div className="text-center">
              <div className="inline-flex items-center justify-center w-16 h-16 bg-purple-100 rounded-full mb-4">
                <Clock size={32} className="text-purple-600" />
              </div>
              <div className="text-2xl font-bold text-gray-800 mb-1">
                {formatTime(summary.time_spent)}
              </div>
              <div className="text-sm text-gray-600">Total Time</div>
            </div>
          </div>

          {/* Session Info */}
          <div className="border-t pt-6 mb-6">
            <div className="grid grid-cols-2 gap-4 text-sm">
              <div>
                <span className="text-gray-600">Role:</span>
                <span className="ml-2 font-semibold text-gray-800">{session.role}</span>
              </div>
              <div>
                <span className="text-gray-600">Level:</span>
                <span className="ml-2 font-semibold text-gray-800">{session.level}</span>
              </div>
            </div>
          </div>

          {/* Skills Analysis */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Strong Skills */}
            {summary.strong_skills.length > 0 && (
              <div className="bg-green-50 rounded-xl p-6">
                <h3 className="font-bold text-green-800 mb-4 flex items-center">
                  <TrendingUp size={20} className="mr-2" />
                  Strong Areas
                </h3>
                <div className="space-y-2">
                  {summary.strong_skills.map((skill, idx) => (
                    <div key={idx} className="flex items-center">
                      <div className="w-2 h-2 bg-green-500 rounded-full mr-3" />
                      <span className="text-green-700">{skill}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Weak Skills */}
            {summary.weak_skills.length > 0 && (
              <div className="bg-red-50 rounded-xl p-6">
                <h3 className="font-bold text-red-800 mb-4 flex items-center">
                  <TrendingDown size={20} className="mr-2" />
                  Areas to Improve
                </h3>
                <div className="space-y-2">
                  {summary.weak_skills.map((skill, idx) => (
                    <div key={idx} className="flex items-center">
                      <div className="w-2 h-2 bg-red-500 rounded-full mr-3" />
                      <span className="text-red-700">{skill}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Question-by-Question Breakdown */}
        <div className="bg-white rounded-2xl shadow-2xl p-8 mb-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Question Breakdown</h2>
          <div className="space-y-4">
            {session.results.map((result, idx) => (
              <div key={idx} className="border-l-4 border-blue-500 bg-gray-50 p-4 rounded">
                <div className="flex justify-between items-start mb-2">
                  <div className="flex-1">
                    <h3 className="font-semibold text-gray-800 mb-1">
                      Question {idx + 1}
                    </h3>
                    <p className="text-sm text-gray-600">{result.question}</p>
                  </div>
                  <div className={`text-2xl font-bold ml-4 ${getGrade(result.score).color}`}>
                    {result.score.toFixed(1)}
                  </div>
                </div>
                <div className="text-xs text-gray-500">
                  Time taken: {formatTime(result.time_taken)}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Action Buttons */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <button
            onClick={() => navigate('/')}
            className="bg-white text-gray-800 py-4 rounded-lg font-bold flex items-center justify-center space-x-2 hover:shadow-xl transition"
          >
            <Home size={20} />
            <span>Start New Interview</span>
          </button>

          <button
            onClick={() => navigate('/dashboard')}
            className="bg-gradient-to-r from-blue-500 to-purple-600 text-white py-4 rounded-lg font-bold flex items-center justify-center space-x-2 hover:shadow-xl transition"
          >
            <BarChart3 size={20} />
            <span>View Dashboard</span>
          </button>
        </div>
      </div>
    </div>
  );
};

export default Results;

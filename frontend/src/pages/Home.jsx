import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getRoles, getLevels, createSession } from '../services/api';
import { Play, Loader, Briefcase, TrendingUp } from 'lucide-react';

const Home = ({ userId }) => {
  const navigate = useNavigate();
  const [roles, setRoles] = useState([]);
  const [levels, setLevels] = useState([]);
  const [selectedRole, setSelectedRole] = useState('');
  const [selectedLevel, setSelectedLevel] = useState('');
  const [numQuestions, setNumQuestions] = useState(10);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [rolesRes, levelsRes] = await Promise.all([
        getRoles(),
        getLevels()
      ]);
      setRoles(rolesRes.data);
      setLevels(levelsRes.data);
    } catch (err) {
      setError('Failed to load data. Please check if backend is running.');
      console.error(err);
    }
  };

  const handleStartInterview = async () => {
    if (!selectedRole || !selectedLevel) {
      setError('Please select both role and level');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await createSession({
        user_id: userId,
        role: selectedRole,
        level: selectedLevel,
        num_questions: numQuestions
      });

      navigate(`/interview/${response.data.session_id}`);
    } catch (err) {
      setError('Failed to create session. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mx-auto px-4 py-12">
      <div className="max-w-4xl mx-auto">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-4">
            AI-Powered Mock Interview
          </h1>
          <p className="text-xl text-white opacity-90">
            Practice with intelligent AI evaluation and get instant feedback
          </p>
        </div>

        {/* Main Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center">
            <Briefcase className="mr-3 text-blue-500" />
            Start Your Interview
          </h2>

          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
              {error}
            </div>
          )}

          <div className="space-y-6">
            {/* Role Selection */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Select Role
              </label>
              <select
                value={selectedRole}
                onChange={(e) => setSelectedRole(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Choose a role...</option>
                {roles.map((role) => (
                  <option key={role} value={role}>
                    {role}
                  </option>
                ))}
              </select>
            </div>

            {/* Level Selection */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Select Difficulty Level
              </label>
              <div className="grid grid-cols-3 gap-4">
                {levels.map((level) => (
                  <button
                    key={level}
                    onClick={() => setSelectedLevel(level)}
                    className={`py-3 px-4 rounded-lg font-semibold transition ${
                      selectedLevel === level
                        ? 'bg-blue-500 text-white shadow-lg'
                        : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                    }`}
                  >
                    {level}
                  </button>
                ))}
              </div>
            </div>

            {/* Number of Questions */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Number of Questions: {numQuestions}
              </label>
              <input
                type="range"
                min="5"
                max="20"
                value={numQuestions}
                onChange={(e) => setNumQuestions(parseInt(e.target.value))}
                className="w-full"
              />
              <div className="flex justify-between text-xs text-gray-500 mt-1">
                <span>5</span>
                <span>20</span>
              </div>
            </div>

            {/* Start Button */}
            <button
              onClick={handleStartInterview}
              disabled={loading || !selectedRole || !selectedLevel}
              className="w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white py-4 rounded-lg font-bold text-lg flex items-center justify-center space-x-2 hover:shadow-xl transition disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? (
                <>
                  <Loader className="animate-spin" size={24} />
                  <span>Creating Session...</span>
                </>
              ) : (
                <>
                  <Play size={24} />
                  <span>Start Interview</span>
                </>
              )}
            </button>
          </div>
        </div>

        {/* Features */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center mb-4">
              <TrendingUp className="text-blue-500" size={24} />
            </div>
            <h3 className="font-bold text-gray-800 mb-2">AI Evaluation</h3>
            <p className="text-gray-600 text-sm">
              Advanced semantic analysis with keyword matching
            </p>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center mb-4">
              <Briefcase className="text-purple-500" size={24} />
            </div>
            <h3 className="font-bold text-gray-800 mb-2">Real-Time Feedback</h3>
            <p className="text-gray-600 text-sm">
              Instant scoring with strengths and weaknesses
            </p>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-lg">
            <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center mb-4">
              <Play className="text-green-500" size={24} />
            </div>
            <h3 className="font-bold text-gray-800 mb-2">Track Progress</h3>
            <p className="text-gray-600 text-sm">
              Monitor your improvement over time
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;

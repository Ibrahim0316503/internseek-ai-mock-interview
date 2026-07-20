import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

const api = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Roles API
export const getRoles = () => api.get('/roles');
export const getLevels = () => api.get('/roles/levels');
export const getDomains = () => api.get('/roles/domains');

// Questions API
export const getQuestions = (params) => api.get('/questions', { params });
export const getQuestionById = (id) => api.get(`/questions/${id}`);
export const getStats = () => api.get('/questions/stats/overview');

// Sessions API
export const createSession = (data) => api.post('/sessions', data);
export const getSession = (sessionId) => api.get(`/sessions/${sessionId}`);
export const submitAnswer = (sessionId, data) => 
  api.post(`/sessions/${sessionId}/submit`, data);
export const getSessionSummary = (sessionId) => 
  api.get(`/sessions/${sessionId}/summary`);
export const getUserSessions = (userId) => 
  api.get(`/sessions/user/${userId}`);

// Dashboard API
export const getDashboard = (userId) => api.get(`/dashboard/${userId}`);

// Evaluation API
export const evaluateAnswer = (data) => api.post('/evaluate', data);

export default api;

import React, { useState, useEffect, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getSession, getQuestionById, submitAnswer } from '../services/api';
import { Clock, Send, Loader, CheckCircle, Volume2, VolumeX, Mic, MicOff } from 'lucide-react';

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const isSpeechRecognitionSupported = !!SpeechRecognition;

const Interview = ({ userId }) => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  
  const [session, setSession] = useState(null);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [userAnswer, setUserAnswer] = useState('');
  const [timeLeft, setTimeLeft] = useState(0);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [feedback, setFeedback] = useState(null);
  const [isListening, setIsListening] = useState(false);
  const [speechStatus, setSpeechStatus] = useState('');
  const recognitionRef = useRef(null);

  const voiceButtonsDisabled = submitting || !!feedback;

  const stopSpeaking = () => {
    if (window.speechSynthesis) {
      window.speechSynthesis.cancel();
    }
  };

  const stopListening = () => {
    if (recognitionRef.current) {
      try {
        recognitionRef.current.stop();
      } catch (err) {
        // ignore stop errors when recognition is not active
      }
      recognitionRef.current = null;
    }
    setIsListening(false);
  };

  useEffect(() => {
    if (!isSpeechRecognitionSupported) {
      setSpeechStatus('Speech recognition is not supported in this browser. Please use Chrome.');
    }
  }, []);

  useEffect(() => {
    stopSpeaking();
    stopListening();
    if (isSpeechRecognitionSupported) {
      setSpeechStatus('');
    }
  }, [currentQuestion?.id]);

  useEffect(() => {
    return () => {
      stopSpeaking();
      stopListening();
    };
  }, []);

  useEffect(() => {
    if (submitting || feedback) {
      stopSpeaking();
      stopListening();
    }
  }, [submitting, feedback]);

  useEffect(() => {
    loadSession();
  }, [sessionId]);

  useEffect(() => {
    if (session && currentQuestionIndex < session.questions.length) {
      loadQuestion(session.questions[currentQuestionIndex]);
    }
  }, [session, currentQuestionIndex]);

  useEffect(() => {
    if (timeLeft > 0 && !feedback) {
      const timer = setTimeout(() => setTimeLeft(timeLeft - 1), 1000);
      return () => clearTimeout(timer);
    }
  }, [timeLeft, feedback]);

  const loadSession = async () => {
    try {
      const response = await getSession(sessionId);
      setSession(response.data);
      setLoading(false);
    } catch (err) {
      console.error('Failed to load session:', err);
      navigate('/');
    }
  };

  const loadQuestion = async (questionId) => {
    try {
      const response = await getQuestionById(questionId);
      setCurrentQuestion(response.data);
      setTimeLeft(response.data.time_limit_sec);
      setUserAnswer('');
      setFeedback(null);
    } catch (err) {
      console.error('Failed to load question:', err);
    }
  };

  const handleSubmit = async () => {
    if (!userAnswer.trim()) {
      alert('Please provide an answer');
      return;
    }

    setSubmitting(true);

    try {
      const timeTaken = currentQuestion.time_limit_sec - timeLeft;
      const response = await submitAnswer(sessionId, {
        session_id: sessionId,
        question_id: currentQuestion.id,
        user_answer: userAnswer,
        time_taken: timeTaken
      });

      setFeedback(response.data);
    } catch (err) {
      console.error('Failed to submit answer:', err);
      alert('Failed to submit answer. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleNext = () => {
    if (currentQuestionIndex + 1 < session.questions.length) {
      setCurrentQuestionIndex(currentQuestionIndex + 1);
    } else {
      navigate(`/results/${sessionId}`);
    }
  };

  const handlePlayQuestion = () => {
    if (!currentQuestion?.question || voiceButtonsDisabled) return;

    stopSpeaking();
    const utterance = new SpeechSynthesisUtterance(currentQuestion.question);
    utterance.lang = 'en-US';
    window.speechSynthesis.speak(utterance);
  };

  const handleStopVoice = () => {
    stopSpeaking();
  };

  const handleStartSpeaking = () => {
    if (!isSpeechRecognitionSupported || voiceButtonsDisabled || isListening) return;

    stopListening();

    const recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = 'en-US';

    recognition.onresult = (event) => {
      let finalTranscript = '';
      for (let i = event.resultIndex; i < event.results.length; i++) {
        if (event.results[i].isFinal) {
          finalTranscript += event.results[i][0].transcript;
        }
      }
      if (finalTranscript) {
        setUserAnswer((prev) => prev + finalTranscript);
      }
    };

    recognition.onerror = () => {
      setIsListening(false);
      setSpeechStatus('Voice stopped');
      recognitionRef.current = null;
    };

    recognition.onend = () => {
      setIsListening(false);
      recognitionRef.current = null;
    };

    recognitionRef.current = recognition;

    try {
      recognition.start();
      setIsListening(true);
      setSpeechStatus('Listening...');
    } catch (err) {
      console.error('Failed to start speech recognition:', err);
      recognitionRef.current = null;
      setSpeechStatus('Voice stopped');
    }
  };

  const handleStopSpeaking = () => {
    stopListening();
    setSpeechStatus('Voice stopped');
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const getScoreColor = (score) => {
    if (score >= 8) return 'text-green-600';
    if (score >= 6) return 'text-blue-600';
    if (score >= 4) return 'text-yellow-600';
    return 'text-red-600';
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <Loader className="animate-spin text-white" size={48} />
      </div>
    );
  }

  if (!currentQuestion) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-white text-xl">Loading question...</div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-4xl mx-auto">
        {/* Progress Bar */}
        <div className="bg-white rounded-lg p-4 mb-6 shadow-lg">
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm font-semibold text-gray-700">
              Question {currentQuestionIndex + 1} of {session.questions.length}
            </span>
            <div className="flex items-center space-x-2">
              <Clock size={20} className={timeLeft < 30 ? 'text-red-500' : 'text-gray-600'} />
              <span className={`font-bold ${timeLeft < 30 ? 'text-red-500' : 'text-gray-700'}`}>
                {formatTime(timeLeft)}
              </span>
            </div>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div
              className="bg-gradient-to-r from-blue-500 to-purple-600 h-2 rounded-full transition-all"
              style={{ width: `${((currentQuestionIndex + 1) / session.questions.length) * 100}%` }}
            />
          </div>
        </div>

        {/* Question Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8 mb-6">
          <div className="mb-6">
            <div className="flex items-center space-x-2 mb-4">
              <span className="px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-sm font-semibold">
                {currentQuestion.level}
              </span>
              <span className="px-3 py-1 bg-purple-100 text-purple-700 rounded-full text-sm font-semibold">
                {currentQuestion.question_type}
              </span>
              <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-semibold">
                {currentQuestion.domain}
              </span>
            </div>
            <div className="flex items-start justify-between gap-4 mb-2">
              <h2 className="text-2xl font-bold text-gray-800 flex-1">
                {currentQuestion.question}
              </h2>
              <div className="flex gap-2 shrink-0">
                <button
                  type="button"
                  onClick={handlePlayQuestion}
                  disabled={voiceButtonsDisabled}
                  className="flex items-center space-x-1 px-3 py-2 bg-blue-100 text-blue-700 rounded-lg text-sm font-semibold hover:bg-blue-200 transition disabled:opacity-50"
                >
                  <Volume2 size={16} />
                  <span>Play Question</span>
                </button>
                <button
                  type="button"
                  onClick={handleStopVoice}
                  disabled={voiceButtonsDisabled}
                  className="flex items-center space-x-1 px-3 py-2 bg-gray-100 text-gray-700 rounded-lg text-sm font-semibold hover:bg-gray-200 transition disabled:opacity-50"
                >
                  <VolumeX size={16} />
                  <span>Stop Voice</span>
                </button>
              </div>
            </div>
            <p className="text-sm text-gray-600">
              Topic: {currentQuestion.topic}
            </p>
          </div>

          {!feedback ? (
            <>
              <div className="flex flex-wrap items-center gap-2 mb-2">
                <button
                  type="button"
                  onClick={handleStartSpeaking}
                  disabled={voiceButtonsDisabled || !isSpeechRecognitionSupported || isListening}
                  className="flex items-center space-x-1 px-3 py-2 bg-green-100 text-green-700 rounded-lg text-sm font-semibold hover:bg-green-200 transition disabled:opacity-50"
                >
                  <Mic size={16} />
                  <span>Start Speaking</span>
                </button>
                <button
                  type="button"
                  onClick={handleStopSpeaking}
                  disabled={voiceButtonsDisabled || !isSpeechRecognitionSupported || !isListening}
                  className="flex items-center space-x-1 px-3 py-2 bg-red-100 text-red-700 rounded-lg text-sm font-semibold hover:bg-red-200 transition disabled:opacity-50"
                >
                  <MicOff size={16} />
                  <span>Stop Speaking</span>
                </button>
                {speechStatus && (
                  <span className="text-sm text-gray-600">{speechStatus}</span>
                )}
              </div>

              <textarea
                value={userAnswer}
                onChange={(e) => setUserAnswer(e.target.value)}
                placeholder="Type your answer here..."
                className="w-full h-48 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none mb-4"
                disabled={submitting}
              />

              <button
                onClick={handleSubmit}
                disabled={submitting || !userAnswer.trim()}
                className="w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white py-3 rounded-lg font-bold flex items-center justify-center space-x-2 hover:shadow-xl transition disabled:opacity-50"
              >
                {submitting ? (
                  <>
                    <Loader className="animate-spin" size={20} />
                    <span>Evaluating...</span>
                  </>
                ) : (
                  <>
                    <Send size={20} />
                    <span>Submit Answer</span>
                  </>
                )}
              </button>
            </>
          ) : (
            <div className="space-y-6">
              {/* Score */}
              <div className="bg-gradient-to-r from-blue-50 to-purple-50 rounded-xl p-6 text-center">
                <div className="text-sm text-gray-600 mb-2">Your Score</div>
                <div className={`text-6xl font-bold ${getScoreColor(feedback.score)}`}>
                  {feedback.score}/10
                </div>
                <div className="flex justify-center space-x-6 mt-4 text-sm">
                  <div>
                    <span className="text-gray-600">Semantic: </span>
                    <span className="font-bold">{feedback.feedback.semantic_score}</span>
                  </div>
                  <div>
                    <span className="text-gray-600">Keywords: </span>
                    <span className="font-bold">{feedback.feedback.keyword_score}</span>
                  </div>
                </div>
              </div>

              {/* Feedback */}
              <div className="space-y-4">
                <div className="bg-green-50 border-l-4 border-green-500 p-4 rounded">
                  <h3 className="font-bold text-green-800 mb-2 flex items-center">
                    <CheckCircle size={20} className="mr-2" />
                    Strengths
                  </h3>
                  <p className="text-green-700">{feedback.feedback.strengths}</p>
                </div>

                {feedback.feedback.weaknesses !== "No major weaknesses identified" && (
                  <div className="bg-yellow-50 border-l-4 border-yellow-500 p-4 rounded">
                    <h3 className="font-bold text-yellow-800 mb-2">Areas to Improve</h3>
                    <p className="text-yellow-700">{feedback.feedback.weaknesses}</p>
                  </div>
                )}

                <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded">
                  <h3 className="font-bold text-blue-800 mb-2">Suggestions</h3>
                  <p className="text-blue-700">{feedback.feedback.improvement_suggestions}</p>
                </div>

                {feedback.feedback.matched_keywords.length > 0 && (
                  <div className="bg-gray-50 p-4 rounded">
                    <h3 className="font-bold text-gray-800 mb-2">Matched Keywords</h3>
                    <div className="flex flex-wrap gap-2">
                      {feedback.feedback.matched_keywords.map((keyword, idx) => (
                        <span key={idx} className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm">
                          {keyword}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>

              <button
                onClick={handleNext}
                className="w-full bg-gradient-to-r from-green-500 to-blue-600 text-white py-3 rounded-lg font-bold hover:shadow-xl transition"
              >
                {currentQuestionIndex + 1 < session.questions.length ? 'Next Question' : 'View Results'}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Interview;

import React, { useState, useEffect } from 'react'
import axios from 'axios'
import TextAnalyzer from './components/TextAnalyzer'
import ResultsDisplay from './components/ResultsDisplay'
import PatternVisualization from './components/PatternVisualization'
import './App.css'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [analysisResult, setAnalysisResult] = useState(null)
  const [patterns, setPatterns] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const analyzeText = async (text, source = 'journal') => {
    setLoading(true)
    setError(null)
    try {
      const response = await axios.post(`${API_BASE}/analyze`, {
        text,
        source,
        timestamp: new Date().toISOString()
      })
      setAnalysisResult(response.data)
      // Refresh patterns
      loadPatterns()
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to analyze text')
      console.error('Analysis error:', err)
    } finally {
      setLoading(false)
    }
  }

  const loadPatterns = async () => {
    try {
      const response = await axios.get(`${API_BASE}/patterns`)
      setPatterns(response.data)
    } catch (err) {
      console.error('Failed to load patterns:', err)
    }
  }

  useEffect(() => {
    loadPatterns()
  }, [])

  return (
    <div className="app">
      <header className="app-header">
        <h1>🧠 Emotion & Wellness Analyzer</h1>
        <p className="subtitle">Detect emotional patterns and get personalized wellness suggestions</p>
      </header>

      <div className="app-content">
        <div className="main-section">
          <TextAnalyzer onAnalyze={analyzeText} loading={loading} />
          
          {error && (
            <div className="error-message">
              ⚠️ {error}
            </div>
          )}

          {analysisResult && (
            <ResultsDisplay result={analysisResult} />
          )}
        </div>

        {patterns && patterns.patterns && patterns.patterns.length > 0 && (
          <div className="patterns-section">
            <PatternVisualization patterns={patterns} />
          </div>
        )}
      </div>
    </div>
  )
}

export default App


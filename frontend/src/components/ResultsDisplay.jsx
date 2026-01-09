import React from 'react'
import { Heart, AlertTriangle, Lightbulb, TrendingUp, TrendingDown } from 'lucide-react'
import './ResultsDisplay.css'

function ResultsDisplay({ result }) {
  const getWellnessColor = (score) => {
    if (score >= 70) return '#10b981' // green
    if (score >= 50) return '#f59e0b' // yellow
    if (score >= 30) return '#ef4444' // orange
    return '#dc2626' // red
  }

  const getWellnessLabel = (score) => {
    if (score >= 70) return 'Good'
    if (score >= 50) return 'Moderate'
    if (score >= 30) return 'Low'
    return 'Critical'
  }

  const getSentimentLabel = (compound) => {
    if (compound > 0.1) return 'Positive'
    if (compound < -0.1) return 'Negative'
    return 'Neutral'
  }

  const topEmotions = Object.entries(result.emotions)
    .filter(([_, value]) => value > 0.1)
    .sort(([_, a], [__, b]) => b - a)
    .slice(0, 5)

  return (
    <div className="results-display">
      <div className="results-header">
        <h2>Analysis Results</h2>
      </div>

      {/* Wellness Score */}
      <div className="wellness-score-card">
        <div className="wellness-icon">
          <Heart size={32} />
        </div>
        <div className="wellness-content">
          <div className="wellness-label">Wellness Score</div>
          <div 
            className="wellness-value"
            style={{ color: getWellnessColor(result.wellness_score) }}
          >
            {result.wellness_score.toFixed(1)} / 100
          </div>
          <div className="wellness-status">
            Status: <strong>{getWellnessLabel(result.wellness_score)}</strong>
          </div>
        </div>
      </div>

      {/* Sentiment */}
      <div className="sentiment-card">
        <h3>Sentiment Analysis</h3>
        <div className="sentiment-bars">
          <div className="sentiment-item">
            <span>Overall: {getSentimentLabel(result.sentiment.compound)}</span>
            <div className="bar-container">
              <div 
                className="bar positive"
                style={{ width: `${Math.abs(result.sentiment.compound) * 100}%` }}
              ></div>
            </div>
            <span className="value">{(result.sentiment.compound * 100).toFixed(1)}%</span>
          </div>
          <div className="sentiment-item">
            <span>Positive</span>
            <div className="bar-container">
              <div 
                className="bar positive"
                style={{ width: `${result.sentiment.positive * 100}%` }}
              ></div>
            </div>
            <span className="value">{(result.sentiment.positive * 100).toFixed(1)}%</span>
          </div>
          <div className="sentiment-item">
            <span>Negative</span>
            <div className="bar-container">
              <div 
                className="bar negative"
                style={{ width: `${result.sentiment.negative * 100}%` }}
              ></div>
            </div>
            <span className="value">{(result.sentiment.negative * 100).toFixed(1)}%</span>
          </div>
          <div className="sentiment-item">
            <span>Neutral</span>
            <div className="bar-container">
              <div 
                className="bar neutral"
                style={{ width: `${result.sentiment.neutral * 100}%` }}
              ></div>
            </div>
            <span className="value">{(result.sentiment.neutral * 100).toFixed(1)}%</span>
          </div>
        </div>
      </div>

      {/* Emotions */}
      {topEmotions.length > 0 && (
        <div className="emotions-card">
          <h3>Detected Emotions</h3>
          <div className="emotions-grid">
            {topEmotions.map(([emotion, value]) => (
              <div key={emotion} className="emotion-item">
                <div className="emotion-label">
                  {emotion.charAt(0).toUpperCase() + emotion.slice(1)}
                </div>
                <div className="emotion-bar-container">
                  <div 
                    className="emotion-bar"
                    style={{ width: `${value * 100}%` }}
                  ></div>
                </div>
                <div className="emotion-value">{(value * 100).toFixed(0)}%</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Stress Indicators */}
      {result.stress_indicators.length > 0 && (
        <div className="stress-card">
          <div className="stress-header">
            <AlertTriangle size={20} />
            <h3>Stress Indicators Detected</h3>
          </div>
          <div className="stress-indicators">
            {result.stress_indicators.map((indicator, idx) => (
              <span key={idx} className="stress-tag">
                {indicator}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Wellness Suggestions */}
      {result.suggestions && result.suggestions.length > 0 && (
        <div className="suggestions-card">
          <div className="suggestions-header">
            <Lightbulb size={20} />
            <h3>Wellness Suggestions</h3>
          </div>
          <div className="suggestions-list">
            {result.suggestions.map((suggestion, idx) => (
              <div key={idx} className="suggestion-item">
                <div className="suggestion-header">
                  <span className="suggestion-title">{suggestion.title}</span>
                  <span className={`priority-badge priority-${suggestion.priority}`}>
                    {suggestion.priority}
                  </span>
                </div>
                <p className="suggestion-description">{suggestion.description}</p>
                <span className="suggestion-category">{suggestion.category}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default ResultsDisplay


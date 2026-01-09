import React from 'react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts'
import { TrendingUp, TrendingDown } from 'lucide-react'
import './PatternVisualization.css'

function PatternVisualization({ patterns }) {
  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
  }

  const chartData = patterns.patterns
    .slice(-10) // Last 10 entries
    .map(p => ({
      date: formatDate(p.timestamp),
      wellness: p.wellness_score,
      stress: p.stress_count * 10, // Scale for visibility
    }))

  const emotionData = Object.entries(patterns.trends || {})
    .map(([emotion, data]) => ({
      emotion: emotion.charAt(0).toUpperCase() + emotion.slice(1),
      average: (data.average * 100).toFixed(1),
      trend: data.trend
    }))
    .sort((a, b) => parseFloat(b.average) - parseFloat(a.average))
    .slice(0, 6)

  return (
    <div className="pattern-visualization">
      <div className="visualization-header">
        <h2>Emotional Patterns Over Time</h2>
        <p>Track your wellness journey</p>
      </div>

      <div className="charts-container">
        {/* Wellness Score Trend */}
        <div className="chart-card">
          <h3>Wellness Score Trend</h3>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
              <XAxis 
                dataKey="date" 
                stroke="#666"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#666"
                domain={[0, 100]}
                tick={{ fontSize: 12 }}
              />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white', 
                  border: '1px solid #e5e7eb',
                  borderRadius: '8px'
                }}
              />
              <Legend />
              <Line 
                type="monotone" 
                dataKey="wellness" 
                stroke="#667eea" 
                strokeWidth={3}
                dot={{ fill: '#667eea', r: 4 }}
                name="Wellness Score"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Emotion Averages */}
        <div className="chart-card">
          <h3>Emotion Averages</h3>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={emotionData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
              <XAxis 
                dataKey="emotion" 
                stroke="#666"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#666"
                tick={{ fontSize: 12 }}
              />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white', 
                  border: '1px solid #e5e7eb',
                  borderRadius: '8px'
                }}
              />
              <Bar 
                dataKey="average" 
                fill="#764ba2"
                radius={[8, 8, 0, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Trends Summary */}
      {patterns.trends && Object.keys(patterns.trends).length > 0 && (
        <div className="trends-summary">
          <h3>Emotion Trends</h3>
          <div className="trends-grid">
            {Object.entries(patterns.trends)
              .filter(([_, data]) => data.average > 0.2)
              .map(([emotion, data]) => (
                <div key={emotion} className="trend-item">
                  <div className="trend-header">
                    <span className="trend-emotion">
                      {emotion.charAt(0).toUpperCase() + emotion.slice(1)}
                    </span>
                    {data.trend === 'increasing' ? (
                      <TrendingUp size={16} className="trend-up" />
                    ) : (
                      <TrendingDown size={16} className="trend-down" />
                    )}
                  </div>
                  <div className="trend-value">
                    {(data.average * 100).toFixed(1)}% average
                  </div>
                </div>
              ))}
          </div>
        </div>
      )}

      {/* Summary Stats */}
      <div className="summary-stats">
        <div className="stat-item">
          <div className="stat-label">Total Entries</div>
          <div className="stat-value">{patterns.patterns.length}</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Avg Wellness</div>
          <div className="stat-value">
            {patterns.patterns.length > 0
              ? (patterns.patterns.reduce((sum, p) => sum + p.wellness_score, 0) / patterns.patterns.length).toFixed(1)
              : '0'}
          </div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Avg Stress Indicators</div>
          <div className="stat-value">
            {patterns.average_stress ? patterns.average_stress.toFixed(1) : '0'}
          </div>
        </div>
      </div>
    </div>
  )
}

export default PatternVisualization


import React, { useState } from 'react'
import { Send, FileText, MessageSquare } from 'lucide-react'
import './TextAnalyzer.css'

function TextAnalyzer({ onAnalyze, loading }) {
  const [text, setText] = useState('')
  const [source, setSource] = useState('journal')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (text.trim().length < 10) {
      alert('Please enter at least 10 characters for analysis')
      return
    }
    onAnalyze(text, source)
  }

  return (
    <div className="text-analyzer">
      <div className="analyzer-header">
        <h2>Enter Your Text</h2>
        <p>Paste journal entries, chat messages, or any text to analyze</p>
      </div>

      <form onSubmit={handleSubmit} className="analyzer-form">
        <div className="source-selector">
          <label>
            <input
              type="radio"
              value="journal"
              checked={source === 'journal'}
              onChange={(e) => setSource(e.target.value)}
            />
            <FileText size={18} />
            Journal
          </label>
          <label>
            <input
              type="radio"
              value="chat"
              checked={source === 'chat'}
              onChange={(e) => setSource(e.target.value)}
            />
            <MessageSquare size={18} />
            Chat
          </label>
        </div>

        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Type or paste your text here... For example: 'I've been feeling really overwhelmed lately with all the deadlines. I can't seem to catch up and I'm constantly anxious about everything.'"
          rows={8}
          className="text-input"
          disabled={loading}
        />

        <div className="char-count">
          {text.length} characters
        </div>

        <button
          type="submit"
          className="analyze-button"
          disabled={loading || text.trim().length < 10}
        >
          {loading ? (
            <>
              <span className="spinner"></span>
              Analyzing...
            </>
          ) : (
            <>
              <Send size={20} />
              Analyze Emotions
            </>
          )}
        </button>
      </form>
    </div>
  )
}

export default TextAnalyzer


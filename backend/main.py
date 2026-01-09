from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import json
import os

from emotion_analyzer import EmotionAnalyzer
from wellness_suggestions import WellnessSuggestions

app = FastAPI(title="Emotion & Wellness Analyzer API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzers
emotion_analyzer = EmotionAnalyzer()
wellness_suggestions = WellnessSuggestions()

# Data storage (in production, use a database)
entries_file = "entries.json"

class TextEntry(BaseModel):
    text: str
    timestamp: Optional[str] = None
    source: Optional[str] = "journal"  # journal, chat, etc.

class AnalysisResult(BaseModel):
    emotions: dict
    sentiment: dict
    stress_indicators: List[str]
    wellness_score: float
    suggestions: List[dict]
    timestamp: str

def load_entries():
    """Load historical entries from file"""
    if os.path.exists(entries_file):
        with open(entries_file, 'r') as f:
            return json.load(f)
    return []

def save_entry(entry_data):
    """Save entry to file"""
    entries = load_entries()
    entries.append(entry_data)
    with open(entries_file, 'w') as f:
        json.dump(entries, f, indent=2)

@app.get("/")
def read_root():
    return {"message": "Emotion & Wellness Analyzer API"}

@app.post("/analyze", response_model=AnalysisResult)
async def analyze_text(entry: TextEntry):
    """Analyze text for emotional patterns and provide wellness suggestions"""
    try:
        # Analyze emotions
        emotions = emotion_analyzer.analyze_emotions(entry.text)
        
        # Analyze sentiment
        sentiment = emotion_analyzer.analyze_sentiment(entry.text)
        
        # Detect stress indicators
        stress_indicators = emotion_analyzer.detect_stress_indicators(entry.text)
        
        # Calculate wellness score
        wellness_score = emotion_analyzer.calculate_wellness_score(emotions, sentiment, stress_indicators)
        
        # Get wellness suggestions
        suggestions = wellness_suggestions.get_suggestions(
            emotions, sentiment, stress_indicators, wellness_score
        )
        
        timestamp = entry.timestamp or datetime.now().isoformat()
        
        result = AnalysisResult(
            emotions=emotions,
            sentiment=sentiment,
            stress_indicators=stress_indicators,
            wellness_score=wellness_score,
            suggestions=suggestions,
            timestamp=timestamp
        )
        
        # Save entry
        save_entry({
            "text": entry.text,
            "timestamp": timestamp,
            "source": entry.source,
            "analysis": result.dict()
        })
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    """Get analysis history"""
    entries = load_entries()
    return {"entries": entries, "count": len(entries)}

@app.get("/patterns")
def get_patterns():
    """Get emotional patterns over time"""
    entries = load_entries()
    
    if not entries:
        return {"patterns": [], "trends": {}}
    
    # Extract patterns
    patterns = []
    emotion_totals = {}
    stress_counts = []
    
    for entry in entries:
        if "analysis" in entry:
            analysis = entry["analysis"]
            patterns.append({
                "timestamp": entry["timestamp"],
                "wellness_score": analysis.get("wellness_score", 0),
                "emotions": analysis.get("emotions", {}),
                "stress_count": len(analysis.get("stress_indicators", []))
            })
            
            # Aggregate emotions
            for emotion, value in analysis.get("emotions", {}).items():
                if emotion not in emotion_totals:
                    emotion_totals[emotion] = []
                emotion_totals[emotion].append(value)
            
            stress_counts.append(len(analysis.get("stress_indicators", [])))
    
    # Calculate trends
    trends = {}
    for emotion, values in emotion_totals.items():
        if values:
            trends[emotion] = {
                "average": sum(values) / len(values),
                "trend": "increasing" if len(values) > 1 and values[-1] > values[0] else "decreasing"
            }
    
    return {
        "patterns": patterns,
        "trends": trends,
        "average_stress": sum(stress_counts) / len(stress_counts) if stress_counts else 0
    }

@app.delete("/history")
def clear_history():
    """Clear analysis history"""
    if os.path.exists(entries_file):
        os.remove(entries_file)
    return {"message": "History cleared"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


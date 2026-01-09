import re
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import nltk
from collections import Counter

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

class EmotionAnalyzer:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        
        # Emotion keywords
        self.emotion_keywords = {
            'anxiety': ['anxious', 'worried', 'nervous', 'panic', 'fear', 'afraid', 'stressed', 'overwhelmed'],
            'sadness': ['sad', 'depressed', 'down', 'unhappy', 'miserable', 'hopeless', 'lonely', 'empty'],
            'anger': ['angry', 'mad', 'furious', 'irritated', 'annoyed', 'frustrated', 'rage'],
            'joy': ['happy', 'joyful', 'excited', 'pleased', 'delighted', 'cheerful', 'content', 'grateful'],
            'fear': ['scared', 'terrified', 'frightened', 'worried', 'anxious', 'nervous'],
            'disgust': ['disgusted', 'revolted', 'sickened', 'repulsed'],
            'surprise': ['surprised', 'shocked', 'amazed', 'astonished'],
            'neutral': []
        }
        
        # Stress indicators
        self.stress_indicators = [
            'exhausted', 'burnout', 'tired', 'drained', 'overwhelmed', 'can\'t cope',
            'too much', 'pressure', 'deadline', 'stressed', 'anxious', 'worried',
            'sleepless', 'insomnia', 'headache', 'tense', 'irritable', 'short fuse',
            'procrastinating', 'avoiding', 'dreading', 'unmotivated', 'stuck'
        ]
    
    def analyze_emotions(self, text):
        """Analyze text for emotional content"""
        text_lower = text.lower()
        emotions = {}
        
        # Count emotion keywords
        for emotion, keywords in self.emotion_keywords.items():
            if emotion == 'neutral':
                continue
            count = sum(1 for keyword in keywords if keyword in text_lower)
            # Normalize to 0-1 scale
            emotions[emotion] = min(count / max(len(keywords), 1), 1.0)
        
        # Use VADER sentiment to enhance emotion detection
        vader_scores = self.vader.polarity_scores(text)
        
        # Adjust emotions based on sentiment
        if vader_scores['compound'] > 0.1:
            emotions['joy'] = min(emotions.get('joy', 0) + 0.3, 1.0)
        elif vader_scores['compound'] < -0.1:
            emotions['sadness'] = min(emotions.get('sadness', 0) + 0.3, 1.0)
            emotions['anxiety'] = min(emotions.get('anxiety', 0) + 0.2, 1.0)
        
        # Use TextBlob for additional sentiment analysis
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.2:
            emotions['joy'] = min(emotions.get('joy', 0) + 0.2, 1.0)
        elif polarity < -0.2:
            emotions['sadness'] = min(emotions.get('sadness', 0) + 0.2, 1.0)
        
        # Ensure all emotions have values
        for emotion in self.emotion_keywords.keys():
            if emotion != 'neutral':
                emotions[emotion] = emotions.get(emotion, 0.0)
        
        return emotions
    
    def analyze_sentiment(self, text):
        """Analyze overall sentiment"""
        vader_scores = self.vader.polarity_scores(text)
        blob = TextBlob(text)
        
        return {
            'compound': vader_scores['compound'],
            'positive': vader_scores['pos'],
            'negative': vader_scores['neg'],
            'neutral': vader_scores['neu'],
            'polarity': blob.sentiment.polarity,
            'subjectivity': blob.sentiment.subjectivity
        }
    
    def detect_stress_indicators(self, text):
        """Detect stress and burnout indicators"""
        text_lower = text.lower()
        detected = []
        
        for indicator in self.stress_indicators:
            if indicator in text_lower:
                detected.append(indicator)
        
        # Check for patterns indicating stress
        stress_patterns = [
            r"can't\s+(handle|deal|cope|manage)",
            r"too\s+much",
            r"so\s+tired",
            r"need\s+a\s+break",
            r"can't\s+do\s+this",
            r"feeling\s+overwhelmed"
        ]
        
        for pattern in stress_patterns:
            if re.search(pattern, text_lower):
                detected.append(pattern)
        
        return list(set(detected))  # Remove duplicates
    
    def calculate_wellness_score(self, emotions, sentiment, stress_indicators):
        """Calculate overall wellness score (0-100)"""
        score = 50  # Start at neutral
        
        # Adjust based on emotions
        positive_emotions = emotions.get('joy', 0) + emotions.get('surprise', 0) * 0.5
        negative_emotions = (
            emotions.get('anxiety', 0) + 
            emotions.get('sadness', 0) + 
            emotions.get('anger', 0) + 
            emotions.get('fear', 0)
        )
        
        score += positive_emotions * 30
        score -= negative_emotions * 40
        
        # Adjust based on sentiment
        score += sentiment['compound'] * 20
        
        # Adjust based on stress indicators
        stress_penalty = min(len(stress_indicators) * 5, 30)
        score -= stress_penalty
        
        # Normalize to 0-100
        score = max(0, min(100, score))
        
        return round(score, 2)


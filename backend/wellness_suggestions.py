class WellnessSuggestions:
    def __init__(self):
        self.suggestion_templates = {
            'high_anxiety': [
                {
                    'title': 'Practice Deep Breathing',
                    'description': 'Try the 4-7-8 breathing technique: inhale for 4 counts, hold for 7, exhale for 8.',
                    'priority': 'high',
                    'category': 'immediate'
                },
                {
                    'title': 'Take a Short Break',
                    'description': 'Step away from your current task for 5-10 minutes. Go for a walk or do some light stretching.',
                    'priority': 'high',
                    'category': 'immediate'
                },
                {
                    'title': 'Mindfulness Exercise',
                    'description': 'Try a 5-minute mindfulness meditation to ground yourself in the present moment.',
                    'priority': 'medium',
                    'category': 'practice'
                }
            ],
            'high_sadness': [
                {
                    'title': 'Reach Out to Someone',
                    'description': 'Connect with a friend, family member, or support person. Social connection can help.',
                    'priority': 'high',
                    'category': 'social'
                },
                {
                    'title': 'Engage in Self-Care',
                    'description': 'Do something kind for yourself today - a warm bath, favorite meal, or hobby.',
                    'priority': 'medium',
                    'category': 'self-care'
                },
                {
                    'title': 'Consider Professional Support',
                    'description': 'If feelings persist, consider speaking with a mental health professional.',
                    'priority': 'medium',
                    'category': 'professional'
                }
            ],
            'high_stress': [
                {
                    'title': 'Prioritize Tasks',
                    'description': 'Break down overwhelming tasks into smaller, manageable steps. Focus on one thing at a time.',
                    'priority': 'high',
                    'category': 'practical'
                },
                {
                    'title': 'Set Boundaries',
                    'description': 'Learn to say no to additional commitments. Protect your time and energy.',
                    'priority': 'high',
                    'category': 'boundaries'
                },
                {
                    'title': 'Physical Activity',
                    'description': 'Engage in physical exercise - even a 15-minute walk can reduce stress levels.',
                    'priority': 'medium',
                    'category': 'physical'
                },
                {
                    'title': 'Sleep Hygiene',
                    'description': 'Ensure you\'re getting 7-9 hours of quality sleep. Create a relaxing bedtime routine.',
                    'priority': 'medium',
                    'category': 'lifestyle'
                }
            ],
            'low_wellness': [
                {
                    'title': 'Take a Mental Health Day',
                    'description': 'If possible, take time off to rest and recharge. Your well-being is important.',
                    'priority': 'high',
                    'category': 'rest'
                },
                {
                    'title': 'Review Your Routine',
                    'description': 'Assess your daily routine. Are there activities causing unnecessary stress?',
                    'priority': 'medium',
                    'category': 'reflection'
                },
                {
                    'title': 'Seek Professional Help',
                    'description': 'Consider speaking with a therapist or counselor for ongoing support.',
                    'priority': 'high',
                    'category': 'professional'
                }
            ],
            'burnout_risk': [
                {
                    'title': 'Reduce Workload',
                    'description': 'Identify tasks that can be delegated, postponed, or eliminated.',
                    'priority': 'high',
                    'category': 'practical'
                },
                {
                    'title': 'Schedule Regular Breaks',
                    'description': 'Build regular breaks into your schedule. Rest is productive.',
                    'priority': 'high',
                    'category': 'lifestyle'
                },
                {
                    'title': 'Reconnect with Purpose',
                    'description': 'Reflect on what matters most to you. Reconnect with your values and goals.',
                    'priority': 'medium',
                    'category': 'reflection'
                }
            ],
            'general_wellness': [
                {
                    'title': 'Gratitude Practice',
                    'description': 'Write down three things you\'re grateful for today.',
                    'priority': 'low',
                    'category': 'practice'
                },
                {
                    'title': 'Stay Hydrated',
                    'description': 'Make sure you\'re drinking enough water throughout the day.',
                    'priority': 'low',
                    'category': 'lifestyle'
                },
                {
                    'title': 'Limit Screen Time',
                    'description': 'Take regular breaks from screens, especially before bedtime.',
                    'priority': 'low',
                    'category': 'lifestyle'
                }
            ]
        }
    
    def get_suggestions(self, emotions, sentiment, stress_indicators, wellness_score):
        """Generate personalized wellness suggestions"""
        suggestions = []
        
        # High anxiety
        if emotions.get('anxiety', 0) > 0.5:
            suggestions.extend(self.suggestion_templates['high_anxiety'][:2])
        
        # High sadness
        if emotions.get('sadness', 0) > 0.5:
            suggestions.extend(self.suggestion_templates['high_sadness'][:2])
        
        # High stress indicators
        if len(stress_indicators) >= 3:
            suggestions.extend(self.suggestion_templates['high_stress'][:3])
        elif len(stress_indicators) >= 1:
            suggestions.extend(self.suggestion_templates['high_stress'][:2])
        
        # Low wellness score
        if wellness_score < 40:
            suggestions.extend(self.suggestion_templates['low_wellness'][:2])
        elif wellness_score < 60:
            suggestions.extend(self.suggestion_templates['low_wellness'][:1])
        
        # Burnout risk
        if len(stress_indicators) >= 5 or wellness_score < 35:
            suggestions.extend(self.suggestion_templates['burnout_risk'][:2])
        
        # Always include some general wellness tips
        if len(suggestions) < 3:
            suggestions.extend(self.suggestion_templates['general_wellness'][:2])
        
        # Remove duplicates and limit to 5 suggestions
        seen = set()
        unique_suggestions = []
        for suggestion in suggestions:
            key = suggestion['title']
            if key not in seen:
                seen.add(key)
                unique_suggestions.append(suggestion)
            if len(unique_suggestions) >= 5:
                break
        
        return unique_suggestions


import joblib
import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import re

class SentimentEngine:
    def __init__(self, model_path='sentiment_model.pkl', vectorizer_path='vectorizer.pkl'):
        try:
            self.model = joblib.load(model_path)
            self.vectorizer = joblib.load(vectorizer_path)
        except:
            self.model = None
            self.vectorizer = None
            print("Warning: Custom model not found. Using fallback.")
        
        self.vader = SentimentIntensityAnalyzer()
        
        # Lazy-load emotion pipeline (don't import transformers at startup)
        self.emotion_pipe = None
        self._emotion_loaded = False
        
    def _load_emotion_pipeline(self):
        """Lazy load the emotion pipeline - only called when needed."""
        if self._emotion_loaded:
            return
        self._emotion_loaded = True
        try:
            from transformers import pipeline
            self.emotion_pipe = pipeline(
                "text-classification", 
                model="j-hartmann/emotion-english-distilroberta-base", 
                top_k=None
            )
            print("Emotion pipeline loaded successfully.")
        except Exception as e:
            self.emotion_pipe = None
            print(f"Emotion pipeline unavailable (torch/transformers issue): {e}")
            print("Using rule-based emotion fallback.")
        
    def get_vader_sentiment(self, text):
        scores = self.vader.polarity_scores(text)
        compound = scores['compound']
        if compound >= 0.05:
            return "positive", compound
        elif compound <= -0.05:
            return "negative", compound
        else:
            return "neutral", compound

    def get_custom_sentiment(self, text):
        if self.model is None or self.vectorizer is None:
            return "neutral", 0.5
        
        vec = self.vectorizer.transform([text])
        pred = self.model.predict(vec)[0]
        probs = self.model.predict_proba(vec)[0]
        
        # Mapping classes to index
        classes = list(self.model.classes_)
        pred_idx = classes.index(pred)
        confidence = probs[pred_idx]
        
        return pred, confidence

    def analyze(self, text):
        v_label, v_score = self.get_vader_sentiment(text)
        c_label, c_conf = self.get_custom_sentiment(text)
        
        # Hybrid Logic
        v_normalized = (v_score + 1) / 2
        
        weight_custom = 0.6
        weight_vader = 0.4
        
        if self.model:
            probs = self.model.predict_proba(self.vectorizer.transform([text]))[0]
            classes = list(self.model.classes_)
            custom_pos_conf = probs[classes.index('positive')] if 'positive' in classes else 0
            custom_neg_conf = probs[classes.index('negative')] if 'negative' in classes else 0
            custom_neu_conf = probs[classes.index('neutral')] if 'neutral' in classes else 0
        else:
            custom_pos_conf = 0.5 if v_label == "positive" else 0.2
            custom_neg_conf = 0.5 if v_label == "negative" else 0.2
            custom_neu_conf = 0.5 if v_label == "neutral" else 0.2

        hybrid_pos = (custom_pos_conf * weight_custom) + ( (max(0, v_score) if v_score > 0 else 0) * weight_vader)
        hybrid_neg = (custom_neg_conf * weight_custom) + ( (abs(v_score) if v_score < 0 else 0) * weight_vader)
        
        v_neu_score = 1 - abs(v_score)
        hybrid_neu = (custom_neu_conf * weight_custom) + (v_neu_score * weight_vader)
        
        scores = {
            "positive": hybrid_pos,
            "negative": hybrid_neg,
            "neutral": hybrid_neu
        }
        
        final_label = max(scores, key=scores.get)
        final_score = scores[final_label]

        # Sarcasm / Mixed Detection
        sarcasm_detected = False
        if v_label == "positive" and c_label == "negative":
            sarcasm_detected = True
        elif "not" in text.lower() and v_label == "positive":
            sarcasm_detected = True
            
        return {
            "text": text,
            "vader": {"label": v_label, "score": v_score},
            "custom": {"label": c_label, "confidence": c_conf},
            "hybrid": {"label": final_label, "confidence": final_score},
            "sarcasm": sarcasm_detected,
            "keywords": self.extract_keywords(text),
            "emotions": self.get_emotions(text)
        }

    def get_emotions(self, text):
        # Try to load the transformer pipeline (lazy, first call only)
        self._load_emotion_pipeline()
        
        if self.emotion_pipe is not None:
            # Use the real model
            results = self.emotion_pipe(text)[0]
            emoji_map = {
                "joy": "😊",
                "anger": "😡",
                "sadness": "😢",
                "fear": "😨",
                "surprise": "😲",
                "disgust": "🤢",
                "neutral": "😐"
            }
            formatted_emotions = []
            for res in results:
                label = res['label'].lower()
                formatted_emotions.append({
                    "label": label,
                    "emoji": emoji_map.get(label, "❓"),
                    "score": res['score']
                })
            return sorted(formatted_emotions, key=lambda x: x['score'], reverse=True)
        else:
            # Rule-based fallback using VADER scores
            return self._rule_based_emotions(text)
    
    def _rule_based_emotions(self, text):
        """Rule-based emotion estimation using VADER + keyword matching."""
        scores = self.vader.polarity_scores(text)
        compound = scores['compound']
        pos = scores['pos']
        neg = scores['neg']
        neu = scores['neu']
        
        text_lower = text.lower()
        
        # Keyword-based emotion signals
        joy_words = {'love', 'happy', 'amazing', 'great', 'wonderful', 'fantastic', 'excellent', 'brilliant', 'awesome', 'best', 'beautiful', 'glad', 'excited', 'perfect', 'incredible', 'enjoy', '😊', '😍', '❤️', '🎉'}
        anger_words = {'hate', 'angry', 'worst', 'terrible', 'useless', 'annoyed', 'furious', 'stupid', 'awful', 'disgusting', 'scam', 'fraud', 'broken', '😡', '🤬'}
        sadness_words = {'sad', 'disappointed', 'regret', 'miss', 'unhappy', 'depressed', 'sorry', 'poor', 'unfortunately', 'heartbreak', '😢', '😭'}
        fear_words = {'scared', 'afraid', 'worry', 'anxious', 'nervous', 'terrified', 'panic', 'risk', 'danger', 'threat', '😨', '😰'}
        surprise_words = {'surprised', 'shock', 'unexpected', 'wow', 'unbelievable', 'incredible', 'astonished', 'speechless', '😲', '😮'}
        disgust_words = {'disgusting', 'gross', 'nasty', 'vile', 'repulsive', 'sick', 'eww', 'revolting', '🤢', '🤮'}
        
        words = set(re.findall(r'\w+', text_lower))
        
        # Calculate raw scores from keyword overlap + VADER
        joy_score = len(words & joy_words) * 0.15 + pos * 0.5
        anger_score = len(words & anger_words) * 0.15 + neg * 0.3
        sadness_score = len(words & sadness_words) * 0.15 + neg * 0.2
        fear_score = len(words & fear_words) * 0.15
        surprise_score = len(words & surprise_words) * 0.15
        disgust_score = len(words & disgust_words) * 0.15
        neutral_score = neu * 0.6
        
        # Ensure at least some minimum scores
        emotions = [
            {"label": "joy", "emoji": "😊", "score": min(joy_score, 1.0)},
            {"label": "anger", "emoji": "😡", "score": min(anger_score, 1.0)},
            {"label": "sadness", "emoji": "😢", "score": min(sadness_score, 1.0)},
            {"label": "fear", "emoji": "😨", "score": min(fear_score, 1.0)},
            {"label": "surprise", "emoji": "😲", "score": min(surprise_score, 1.0)},
            {"label": "disgust", "emoji": "🤢", "score": min(disgust_score, 1.0)},
            {"label": "neutral", "emoji": "😐", "score": min(neutral_score, 1.0)},
        ]
        
        # Normalize scores to sum to ~1.0
        total = sum(e['score'] for e in emotions)
        if total > 0:
            for e in emotions:
                e['score'] = e['score'] / total
        else:
            # Default to neutral
            for e in emotions:
                e['score'] = 1/7
        
        return sorted(emotions, key=lambda x: x['score'], reverse=True)

    def extract_keywords(self, text):
        # Basic keyword extraction using regex and importance
        words = re.findall(r'\w+', text.lower())
        stopwords = set(['this', 'is', 'a', 'the', 'it', 'was', 'so', 'to', 'for', 'of', 'and', 'i'])
        meaningful_words = [w for w in words if w not in stopwords and len(w) > 2]
        return list(set(meaningful_words))[:5]

    def generate_feedback(self, result):
        label = result['hybrid']['label']
        conf = result['hybrid']['confidence']
        sarcasm = result['sarcasm']
        keywords = ", ".join(result['keywords'])
        
        if sarcasm:
            return "Our system detected potential sarcasm or mixed sentiment. While the words might seem positive, the underlying tone suggests dissatisfaction."
        
        if label == "positive":
            return f"Your sentiment is overwhelmingly positive ({conf:.2f} confidence). Key drivers: {keywords}. RECOMMENDATION: Maintain current strategy and engage with positive users."
        elif label == "negative":
            return f"Caution: Negative sentiment detected ({conf:.2f} confidence). Concerns raised around: {keywords}. RECOMMENDATION: Immediate response required to address these pain points."
        else:
            return "The sentiment is neutral. The audience seems indifferent. RECOMMENDATION: Try more engaging content to spark a reaction."

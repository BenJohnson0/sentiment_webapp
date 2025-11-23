from transformers import pipeline
import torch

class SentimentAnalyzer:
    def __init__(self):
        """Initialize the sentiment analysis model"""
        print("Loading sentiment model...")
        
        # Use CPU or GPU if available
        device = 0 if torch.cuda.is_available() else -1
        
        # Load emotion classification model
        self.model = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None,
            device=device
        )
        print("Model loaded successfully!")
    
    def analyze(self, text: str) -> dict:
        """
        Analyze sentiment and emotions in text
        Returns: dict with sentiment, emotions, and confidence
        """
        results = self.model(text)[0]
        
        # Get top emotion
        top_emotion = max(results, key=lambda x: x['score'])
        
        # Create emotion dictionary
        emotions = {result['label']: round(result['score'], 3) for result in results}
        
        # Map to sentiment categories
        positive_emotions = ['joy', 'love', 'surprise']
        negative_emotions = ['anger', 'sadness', 'fear', 'disgust']
        
        if top_emotion['label'] in positive_emotions:
            sentiment = "positive"
        elif top_emotion['label'] in negative_emotions:
            sentiment = "negative"
        else:
            sentiment = "neutral"
        
        return {
            "text": text,
            "sentiment": sentiment,
            "emotions": emotions,
            "confidence": round(top_emotion['score'], 3)
        }
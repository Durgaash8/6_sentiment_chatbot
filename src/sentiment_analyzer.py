import joblib
import os

class SentimentAnalyzer:
    def __init__(self):
        base_path = os.path.dirname(__file__)
        self.model = joblib.load(os.path.join(base_path, "../models/sentiment_model.pkl"))
        self.vectorizer = joblib.load(os.path.join(base_path, "../models/vectorizer.pkl"))

    def analyze(self, text: str) -> str:
        vec = self.vectorizer.transform([text])
        prediction = self.model.predict(vec)[0]
        return "positive" if prediction == 1 else "negative"

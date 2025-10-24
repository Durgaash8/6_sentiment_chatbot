from src.sentiment_analyzer import SentimentAnalyzer

class ChatBot:
    def __init__(self):
        self.sentiment_analyzer = SentimentAnalyzer()

    def get_response(self, user_message: str) -> str:
        sentiment = self.sentiment_analyzer.analyze(user_message)

        if sentiment == "positive":
            return "That's wonderful! Keep it up."
        elif sentiment == "negative":
            return "I understand. I'm here to listen if you want to share more."
        else:
            return "Okay, tell me more."

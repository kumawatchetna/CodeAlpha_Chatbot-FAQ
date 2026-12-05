import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
FAQ_PATH = BASE_DIR / "faqs.json"

# A compact stop-word set keeps preprocessing self-contained (no NLTK downloads).
STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "what", "which", "who",
    "when", "where", "why", "how", "do", "does", "did", "i", "we", "you",
    "it", "to", "of", "for", "in", "on", "and", "or", "with", "my", "me",
    "can", "could", "should", "would", "please", "tell", "about"
}

stemmer = PorterStemmer()

def preprocess(text: str) -> str:
    """Tokenize, normalize, remove stop words, and stem the text."""
    tokens = wordpunct_tokenize(text.lower())
    cleaned = []
    for token in tokens:
        if re.fullmatch(r"[a-z0-9]+", token) and token not in STOP_WORDS:
            cleaned.append(stemmer.stem(token))
    return " ".join(cleaned)

class FAQChatbot:
    def __init__(self, faq_path=FAQ_PATH, threshold=0.20):
        with open(faq_path, "r", encoding="utf-8") as file:
            self.faqs = json.load(file)

        self.questions = [item["question"] for item in self.faqs]
        processed_questions = [preprocess(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.question_matrix = self.vectorizer.fit_transform(processed_questions)
        self.threshold = threshold

    def get_answer(self, user_question: str):
        if not user_question.strip():
            return "Please type a question so I can help.", 0.0

        processed = preprocess(user_question)
        if not processed:
            return "I couldn't understand that question. Please try using different words.", 0.0

        user_vector = self.vectorizer.transform([processed])
        scores = cosine_similarity(user_vector, self.question_matrix)[0]
        best_index = scores.argmax()
        best_score = float(scores[best_index])

        if best_score < self.threshold:
            return (
                "Sorry, I couldn't find a close FAQ match. Please rephrase your question "
                "or contact CodeAlpha using the contact details in the FAQ list.",
                best_score
            )

        return self.faqs[best_index]["answer"], best_score

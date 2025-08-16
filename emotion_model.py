import joblib

# Load model and vectorizer
model = joblib.load("emotion_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

def detect_emotion(text):
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]
    return prediction
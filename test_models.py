# Save as test_models.py
import joblib
try:
    model = joblib.load("emotion_model.pkl")
    vectorizer = joblib.load("tfidf_vectorizer.pkl")
    label_encoder = joblib.load("label_encoder.pkl")
    print("Models loaded successfully")
    print("Label encoder classes:", label_encoder.classes_)
except Exception as e:
    print("Model loading error:", e)
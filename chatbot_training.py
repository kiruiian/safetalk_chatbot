import nltk
import string
import re
import pandas as pd
import joblib

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# 📥 NLTK setup
nltk.data.path.append(r'C:\Users\Anderson\nltk_data')
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# 📂 Load dataset
df = pd.read_csv(r'C:\Users\Anderson\Desktop\SafeTalk Chatbot - Copy\data\processed\goemotions_final.csv')

# 🧹 Preprocessing
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = text.lower()
    text = ''.join([char for char in text if char not in string.punctuation])
    text = re.sub(r'\d+', '', text)
    tokens = word_tokenize(text)
    tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]
    return ' '.join(tokens)

df['processed_text'] = df['text'].apply(preprocess_text)
df.dropna(inplace=True)

# 🔠 Label Encoding
label_encoder = LabelEncoder()
df['encoded_emotion'] = label_encoder.fit_transform(df['emotion'])

# 🧪 Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    df['processed_text'], df['encoded_emotion'], test_size=0.2, random_state=42
)

# 🔤 TF-IDF Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 🧠 Model Training
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# 📊 Evaluation
y_pred = model.predict(X_test_vec)
print("📊 Test Classification Report:")
print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))

# 📈 Export Metrics for Dashboard
report = classification_report(y_test, y_pred, target_names=label_encoder.classes_, output_dict=True)
report_df = pd.DataFrame(report).transpose()
report_df.to_csv("emotion_metrics.csv", index=True)

# 💾 Save Artifacts with Versioning
joblib.dump(model, "emotion_model_28.pkl")
joblib.dump(vectorizer, "tfidf_vectorizer_28.pkl")
joblib.dump(label_encoder, "label_encoder_28.pkl")

print("✅ Training complete. Model, vectorizer, encoder, and metrics saved.")
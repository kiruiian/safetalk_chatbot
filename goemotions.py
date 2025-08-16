import pandas as pd
from sklearn.preprocessing import LabelEncoder
import os

# Step 1: Load and merge all CSVs
print("📥 Loading GoEmotions files...")
paths = [
    "data/full_dataset/goemotions_1.csv",
    "data/full_dataset/goemotions_2.csv",
    "data/full_dataset/goemotions_3.csv"
]
dfs = [pd.read_csv(path) for path in paths]
df = pd.concat(dfs, ignore_index=True)
print(f"✅ Merged dataset with {len(df)} rows.")

# Step 2: Extract primary emotion label
print("🔍 Extracting primary emotion labels...")
emotion_columns = df.columns[3:]  # Assuming first 3 columns are id, text, author

def get_primary_emotion(row):
    for emotion in emotion_columns:
        if row[emotion] == 1:
            return emotion
    return "neutral"

df['emotion'] = df.apply(get_primary_emotion, axis=1)

# Step 3: Filter for target emotions
target_emotions = [
    'admiration', 'amusement', 'anger', 'annoyance', 'approval',
    'caring', 'confusion', 'curiosity', 'desire', 'disappointment',
    'disapproval', 'disgust', 'embarrassment', 'excitement', 'fear',
    'gratitude', 'grief', 'joy', 'love', 'nervousness',
    'optimism', 'pride', 'realization', 'relief', 'remorse',
    'sadness', 'surprise', 'neutral'
]
filtered_df = df[df['emotion'].isin(target_emotions)]
print(f"🧹 Filtered dataset to {len(filtered_df)} rows with target emotions.")

# Step 4: Encode emotion labels
print("🔢 Encoding emotion labels...")
le = LabelEncoder()
filtered_df['encoded_emotion'] = le.fit_transform(filtered_df['emotion'])

# Step 5: Save final dataset
os.makedirs("data/processed", exist_ok=True)
filtered_df[['text', 'emotion', 'encoded_emotion']].to_csv("data/processed/goemotions_final.csv", index=False)
print("✅ Final dataset saved to data/processed/goemotions_final.csv")
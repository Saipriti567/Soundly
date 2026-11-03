
import pandas as pd
import numpy as np
import pickle
import re

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "Bollywood_Songs_With_Album_Genre.csv"
ML_DIR = BASE_DIR / "ml"

# Load dataset
df = pd.read_csv(DATASET_PATH)

# Correct album column name
if "album" not in df.columns and "Unnamed: 5" in df.columns:
    df = df.rename(columns={"Unnamed: 5": "album"})

# Handle missing values
features = ["song_name", "artist", "album", "genre", "lyrics"]

for col in features:
    df[col] = df[col].fillna("").astype(str)

# Text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

for col in features:
    df[col + "_clean"] = df[col].apply(clean_text)

# Feature weights
weights = {
    "lyrics": 0.40,
    "genre": 0.25,
    "artist": 0.20,
    "album": 0.10,
    "song_name": 0.05
}

# Calculate individual similarity scores
hybrid_similarity = np.zeros((len(df), len(df)))

for feature, weight in weights.items():

    print(f"Processing {feature}...")

    vectorizer = TfidfVectorizer(
        stop_words="english" if feature == "lyrics" else None,
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    vectors = vectorizer.fit_transform(
        df[feature + "_clean"]
    )

    feature_similarity = cosine_similarity(vectors)

    hybrid_similarity += weight * feature_similarity

# Save updated dataset
with open(ML_DIR / "songs_df.pkl", "wb") as f:
    pickle.dump(df, f)

# Save hybrid similarity matrix
with open(ML_DIR / "hybrid_similarity.pkl", "wb") as f:
    pickle.dump(hybrid_similarity, f)

print("\nHybrid recommendation model built successfully!")
print("Total songs:", len(df))
print("Similarity matrix:", hybrid_similarity.shape)
print("Duplicate song titles:", df["song_name"].duplicated().sum())
print("Saved to:", ML_DIR)

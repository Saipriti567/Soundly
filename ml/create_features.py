
import pandas as pd

df = pd.read_csv("dataset/processed/global_music_dataset.csv")

# Handle missing values
for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    df[col] = df[col].fillna("").replace("Unknown", "")

for col in ["ARTIST_NAME", "TRACK_NAME", "ALBUM_NAME"]:
    df[col] = df[col].fillna("")

# Create weighted music features
df["CONTENT"] = (
    (df["GENRE"].str.replace(";", " ", regex=False) + " ") * 3 +
    (df["MOOD"].str.replace(";", " ", regex=False) + " ") * 2 +
    (df["INSTRUMENTS"].str.replace(";", " ", regex=False) + " ") * 2 +
    (df["ARTIST_NAME"] + " ") +
    (df["ALBUM_NAME"] + " ") +
    (df["TRACK_NAME"] + " ")
)

df["CONTENT"] = (
    df["CONTENT"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Save feature dataset
df.to_csv(
    "dataset/processed/music_features.csv",
    index=False,
    encoding="utf-8-sig"
)

print("IMPROVED MUSIC FEATURES CREATED!")
print("Total songs:", len(df))
print("Unique content:", df["CONTENT"].nunique())

print("\nSample features:")
print(df[["TRACK_NAME", "CONTENT"]].head(5).to_string(index=False))

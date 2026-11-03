import pandas as pd

df = pd.read_csv("dataset/processed/global_music_dataset.csv")

# Clean genre tags
def clean_genre(value):
    if value == "Unknown":
        return "Unknown"

    genres = value.split(";")

    cleaned = []
    for genre in genres:
        genre = genre.replace("genre---", "")
        cleaned.append(genre.strip())

    return ";".join(cleaned)

df["GENRE"] = df["GENRE"].apply(clean_genre)

# Fill missing artist names
df["ARTIST_NAME"] = df["ARTIST_NAME"].fillna("Unknown")

# Save cleaned dataset
df.to_csv(
    "dataset/processed/global_music_dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

print("GENRE CLEANING COMPLETED!")
print("\nSample cleaned genres:")
print(df["GENRE"].head(10))

print("\nTotal songs:", len(df))
print("Unique genres:", df[df["GENRE"] != "Unknown"]["GENRE"]
      .str.split(";").explode().nunique())
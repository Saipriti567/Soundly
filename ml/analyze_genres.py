import pandas as pd

df = pd.read_csv("dataset/processed/global_music_dataset.csv")

# Extract individual genre tags
genre_tags = df[df["GENRE"] != "Unknown"]["GENRE"].str.split(";")

all_genres = genre_tags.explode()

# Remove extra spaces
all_genres = all_genres.str.strip()

print("TOTAL INDIVIDUAL GENRE TAGS:", len(all_genres))
print("UNIQUE INDIVIDUAL GENRES:", all_genres.nunique())

print("\nTOP 20 MOST COMMON GENRES:")
print(all_genres.value_counts().head(20))

print("\nGENRE ANALYSIS COMPLETED!")
import pandas as pd

file_path = "dataset/processed/global_music_dataset.csv"

df = pd.read_csv(file_path)

def clean_tags(value):
    if pd.isna(value) or value == "Unknown":
        return "Unknown"

    tags = value.split(";")
    cleaned = []

    for tag in tags:
        tag = tag.split("---", 1)[-1]
        cleaned.append(tag.strip())

    return ";".join(cleaned)

# Clean all three tag columns
for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    df[col] = df[col].apply(clean_tags)

# Fill missing artist names
df["ARTIST_NAME"] = df["ARTIST_NAME"].fillna("Unknown")

# Save updated dataset
df.to_csv(file_path, index=False, encoding="utf-8-sig")

print("ALL TAGS CLEANED SUCCESSFULLY!")

print("\nSample records:")
print(df[["GENRE", "MOOD", "INSTRUMENTS"]].head(10))

print("\nUnique individual tags:")

for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    tags = df[df[col] != "Unknown"][col].str.split(";").explode()
    print(col, ":", tags.nunique())

print("\nTotal songs:", len(df))
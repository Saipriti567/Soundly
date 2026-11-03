
from pathlib import Path
import pandas as pd

DATA_DIR = Path("dataset/original")
OUTPUT_DIR = Path("dataset/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Read metadata while preserving extra tab-separated fields
metadata = []

with open(DATA_DIR / "raw.meta.tsv", "r", encoding="utf-8") as f:
    next(f)

    for line in f:
        fields = line.rstrip("\n").split("\t")

        if len(fields) >= 8:
            metadata.append([
                fields[0],
                fields[1],
                fields[2],
                fields[3],
                fields[4],
                fields[5],
                fields[6],
                "\t".join(fields[7:])
            ])

meta = pd.DataFrame(metadata, columns=[
    "TRACK_ID", "ARTIST_ID", "ALBUM_ID",
    "TRACK_NAME", "ARTIST_NAME", "ALBUM_NAME",
    "RELEASEDATE", "URL"
])

# 2. Read tag files
def read_tags(filename):
    records = []

    with open(DATA_DIR / filename, "r", encoding="utf-8") as f:
        next(f)

        for line in f:
            fields = line.rstrip("\n").split("\t")

            if len(fields) >= 6:
                records.append([
                    fields[0],
                    ";".join(fields[5:])
                ])

    return pd.DataFrame(records, columns=["TRACK_ID", "TAGS"])

genre = read_tags("autotagging_genre.tsv")
mood = read_tags("autotagging_moodtheme.tsv")
instrument = read_tags("autotagging_instrument.tsv")

# 3. Rename tag columns
genre = genre.rename(columns={"TAGS": "GENRE"})
mood = mood.rename(columns={"TAGS": "MOOD"})
instrument = instrument.rename(columns={"TAGS": "INSTRUMENTS"})

# 4. Merge all datasets
final = meta.merge(genre, on="TRACK_ID", how="left")
final = final.merge(mood, on="TRACK_ID", how="left")
final = final.merge(instrument, on="TRACK_ID", how="left")

# 5. Clean missing tag values
for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    final[col] = final[col].fillna("Unknown")

# 6. Select final columns
final = final[[
    "TRACK_ID",
    "TRACK_NAME",
    "ARTIST_NAME",
    "ALBUM_NAME",
    "RELEASEDATE",
    "GENRE",
    "MOOD",
    "INSTRUMENTS",
    "URL"
]]

# 7. Remove duplicate tracks
final = final.drop_duplicates(subset="TRACK_ID")

# 8. Save complete merged dataset
output_file = OUTPUT_DIR / "global_music_dataset.csv"
final.to_csv(output_file, index=False, encoding="utf-8-sig")

print("\nGLOBAL MUSIC DATASET CREATED")
print("Total songs:", len(final))
print("Unique tracks:", final["TRACK_ID"].nunique())
print("Columns:", list(final.columns))
print("Saved to:", output_file)

print("\nSample records:")
print(final.head(5).to_string(index=False))

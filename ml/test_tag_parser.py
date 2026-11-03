
from pathlib import Path
import pandas as pd

DATA_DIR = Path("dataset/original")

files = [
    "autotagging_genre.tsv",
    "autotagging_moodtheme.tsv",
    "autotagging_instrument.tsv"
]

columns = [
    "TRACK_ID",
    "ARTIST_ID",
    "ALBUM_ID",
    "PATH",
    "DURATION",
    "TAGS"
]

for filename in files:

    path = DATA_DIR / filename
    records = []

    with open(path, "r", encoding="utf-8") as f:

        next(f)  # Skip header

        for line in f:
            fields = line.rstrip("\n").split("\t")

            if len(fields) >= 6:
                records.append([
                    fields[0],
                    fields[1],
                    fields[2],
                    fields[3],
                    fields[4],
                    ";".join(fields[5:])
                ])

    df = pd.DataFrame(records, columns=columns)

    print("\n", "=" * 50)
    print(filename)
    print("Total records:", len(df))
    print("Unique tracks:", df["TRACK_ID"].nunique())
    print("\nSample records:")
    print(df.head(5).to_string(index=False))

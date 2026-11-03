
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "dataset" / "original"

# Dataset files
files = {
    "metadata": "raw.meta.tsv",
    "genre": "autotagging_genre.tsv",
    "mood": "autotagging_moodtheme.tsv",
    "instrument": "autotagging_instrument.tsv"
}

datasets = {}

print("=" * 60)
print("       MTG-JAMENDO DATASET INSPECTION")
print("=" * 60)

# Load all four files
for name, filename in files.items():

    file_path = DATA_DIR / filename

    print(f"\nLoading: {filename}")

    if not file_path.exists():
        print("ERROR: File not found!")
        continue

    try:
        df = pd.read_csv(
            file_path,
            sep="\t",
            dtype=str,
            keep_default_na=False,
            on_bad_lines="warn"
        )

        datasets[name] = df

        print("Successfully loaded!")
        print("Rows:", len(df))
        print("Columns:", list(df.columns))

        print("\nFirst 3 records:")
        print(df.head(3).to_string(index=False))

        print("\nMissing values:")
        print((df == "").sum())

        if "TRACK_ID" in df.columns:
            print("\nDuplicate TRACK_IDs:",
                  df["TRACK_ID"].duplicated().sum())

    except Exception as e:
        print("Error:", e)


# Metadata analysis
if "metadata" in datasets:

    df = datasets["metadata"]

    print("\n" + "=" * 60)
    print("              METADATA ANALYSIS")
    print("=" * 60)

    for col in [
        "TRACK_ID",
        "TRACK_NAME",
        "ARTIST_NAME",
        "ALBUM_NAME",
        "RELEASEDATE"
    ]:
        if col in df.columns:
            print(f"Unique {col}: {df[col].nunique()}")

    print("\nMost common artists:")
    print(df["ARTIST_NAME"].value_counts().head(10))

    print("\nMost common albums:")
    print(df["ALBUM_NAME"].value_counts().head(10))


# Track ID overlap analysis
if "metadata" in datasets:

    metadata_ids = set(datasets["metadata"]["TRACK_ID"])

    print("\n" + "=" * 60)
    print("             TRACK ID ANALYSIS")
    print("=" * 60)

    for name in ["genre", "mood", "instrument"]:

        if name in datasets:

            tag_ids = set(datasets[name]["TRACK_ID"])

            print(f"\n{name.upper()}")
            print("Unique track IDs:", len(tag_ids))
            print("Matching metadata IDs:",
                  len(metadata_ids & tag_ids))
            print("IDs without metadata:",
                  len(tag_ids - metadata_ids))


print("\n" + "=" * 60)
print("          INSPECTION COMPLETED")
print("=" * 60)

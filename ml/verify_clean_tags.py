import pandas as pd

df = pd.read_csv("dataset/processed/global_music_dataset.csv")

print("MOOD TAG SAMPLES:")
mood = df[df["MOOD"] != "Unknown"]["MOOD"]
print(mood.head(10).to_string(index=False))

print("\nINSTRUMENT TAG SAMPLES:")
instruments = df[df["INSTRUMENTS"] != "Unknown"]["INSTRUMENTS"]
print(instruments.head(10).to_string(index=False))

print("\nTAG COVERAGE:")
for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    available = (df[col] != "Unknown").sum()
    print(f"{col}: {available} / {len(df)} songs")

print("\nVERIFICATION COMPLETED!")
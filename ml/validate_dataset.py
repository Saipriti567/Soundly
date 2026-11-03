import pandas as pd

df = pd.read_csv("dataset/processed/global_music_dataset.csv")

print("DATASET SHAPE:")
print(df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nUNKNOWN TAG COUNTS:")
for col in ["GENRE", "MOOD", "INSTRUMENTS"]:
    print(col, ":", (df[col] == "Unknown").sum())

print("\nNUMBER OF UNIQUE GENRES:")
print(df["GENRE"].nunique())

print("\nSAMPLE GENRES:")
print(df["GENRE"].value_counts().head(10))

print("\nDATASET VALIDATION COMPLETED!")
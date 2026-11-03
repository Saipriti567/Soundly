
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================================
# 1. LOAD MUSIC DATASET
# ==========================================

df = pd.read_csv("dataset/processed/music_features.csv")

df["CONTENT"] = df["CONTENT"].fillna("")
df["ARTIST_NAME"] = df["ARTIST_NAME"].fillna("Unknown")
df["TRACK_NAME"] = df["TRACK_NAME"].fillna("")

print("DATASET LOADED SUCCESSFULLY!")
print("Total songs:", len(df))


# ==========================================
# 2. TF-IDF VECTORIZATION
# ==========================================

tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=20000,
    ngram_range=(1, 2)
)

tfidf_matrix = tfidf.fit_transform(df["CONTENT"])

print("\nTF-IDF MATRIX CREATED!")
print("Matrix shape:", tfidf_matrix.shape)


# ==========================================
# 3. COSINE SIMILARITY
# ==========================================

cosine_sim = cosine_similarity(
    tfidf_matrix,
    dense_output=False
)

print("\nCOSINE SIMILARITY CALCULATED!")


# ==========================================
# 4. RECOMMENDATION FUNCTION
# ==========================================

def recommend_songs(song_name, number_of_recommendations=10):

    matches = df[
        df["TRACK_NAME"].str.contains(
            song_name,
            case=False,
            na=False,
            regex=False
        )
    ]

    if matches.empty:
        print("\nSong not found!")
        return

    song_index = matches.index[0]
    selected_song = df.iloc[song_index]

    similarity_scores = cosine_sim[
        song_index
    ].toarray().flatten()

    # Sort songs by similarity
    similar_songs = sorted(
        enumerate(similarity_scores),
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []
    artist_count = {}

    # Maximum 2 songs from each artist
    max_per_artist = 2

    for index, score in similar_songs:

        if index == song_index:
            continue

        artist = df.iloc[index]["ARTIST_NAME"]

        if artist_count.get(artist, 0) >= max_per_artist:
            continue

        recommendations.append((index, score))

        artist_count[artist] = (
            artist_count.get(artist, 0) + 1
        )

        if len(recommendations) == number_of_recommendations:
            break

    # ======================================
    # 5. DISPLAY RECOMMENDATIONS
    # ======================================

    print("\n" + "=" * 85)
    print("MUSIC RECOMMENDATIONS")
    print("=" * 85)

    print("Selected Song:", selected_song["TRACK_NAME"])
    print("Artist:", selected_song["ARTIST_NAME"])
    print("Genre:", selected_song["GENRE"])

    print("-" * 85)

    for index, score in recommendations:

        song = df.iloc[index]

        print(
            song["TRACK_NAME"],
            "| Artist:", song["ARTIST_NAME"],
            "| Genre:", song["GENRE"],
            "| Similarity:", round(score, 3)
        )

    # ======================================
    # 6. MODEL EVALUATION
    # ======================================

    total = len(recommendations)

    if total == 0:
        print("\nNo recommendations available.")
        return

    artists = set()
    genre_matches = 0
    similarity_total = 0

    selected_genres = set(
        str(selected_song["GENRE"]).split(";")
    ) - {"Unknown", "nan", ""}

    for index, score in recommendations:

        song = df.iloc[index]

        artists.add(song["ARTIST_NAME"])

        similarity_total += score

        song_genres = set(
            str(song["GENRE"]).split(";")
        ) - {"Unknown", "nan", ""}

        if selected_genres.intersection(song_genres):
            genre_matches += 1

    # Calculate evaluation metrics
    artist_diversity = len(artists)

    genre_consistency = (
        genre_matches / total
    ) * 100 if selected_genres else 0

    average_similarity = (
        similarity_total / total
    )

    # Display evaluation results
    print("\n" + "=" * 85)
    print("RECOMMENDATION EVALUATION")
    print("=" * 85)

    print("Total recommendations:", total)

    print(
        "Different artists:",
        artist_diversity
    )

    print(
        "Genre consistency:",
        round(genre_consistency, 2), "%"
    )

    print(
        "Average similarity:",
        round(average_similarity, 3)
    )

    print("=" * 85)


# ==========================================
# 7. TEST RECOMMENDATION SYSTEM
# ==========================================

recommend_songs("Intro chiante")

recommend_songs("Aide toi...")

recommend_songs("Une charogne")

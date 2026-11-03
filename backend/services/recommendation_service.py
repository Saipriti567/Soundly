
import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ML_DIR = BASE_DIR / "ml"

# Load the updated song dataset
with open(ML_DIR / "songs_df.pkl", "rb") as f:
    songs = pickle.load(f)

# Load the new hybrid similarity matrix
with open(ML_DIR / "hybrid_similarity.pkl", "rb") as f:
    similarity = pickle.load(f)


def get_all_songs():
    return songs["song_name"].tolist()


def get_song_details(song_name):

    song_name = song_name.strip().lower()
    songs_lower = songs["song_name"].str.lower()

    matches = songs[songs_lower == song_name]

    if matches.empty:
        return None

    song = matches.iloc[0]

    return {
        "song_name": song["song_name"],
        "artist": song["artist"],
        "album": song["album"],
        "genre": song["genre"],
        "thumbnail": song["thumbnail"]
    }


def recommend_songs(song_name):

    song_name = song_name.strip().lower()
    songs_lower = songs["song_name"].str.lower()

    matches = songs[songs_lower == song_name]

    if matches.empty:
        return []

    # Select the first matching song
    index = matches.index[0]

    # Get hybrid similarity scores
    scores = similarity[index]

    # Sort songs by similarity
    ranked_songs = sorted(
        enumerate(scores),
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for song_index, score in ranked_songs:

        # Skip the selected song and duplicate titles
        if songs.iloc[song_index]["song_name"].lower() == song_name:
            continue

        song = songs.iloc[song_index]

        recommendations.append({
            "song_name": song["song_name"],
            "artist": song["artist"],
            "album": song["album"],
            "genre": song["genre"],
            "thumbnail": song["thumbnail"],
            "similarity_score": round(float(score), 4)
        })

        if len(recommendations) == 4:
            break

    return recommendations

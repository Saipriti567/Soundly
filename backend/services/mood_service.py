
from backend.services.recommendation_service import songs


MOOD_GENRE_MAPPING = {
    "sad": ["sufi", "ghazal", "qawwali", "hindi indie"],
    "happy": [
        "punjabi pop", "gujarati garba", "tamil dance",
        "bollywood", "hindi pop"
    ],
    "romantic": ["bollywood", "hindi pop", "sufi", "hindi indie"],
    "relaxed": ["sufi", "ghazal", "devotional", "indian indie"],
    "energetic": [
        "bhangra", "punjabi pop", "desi hip hop",
        "hindi hip hop", "tamil dance"
    ],
    "motivated": [
        "desi hip hop", "hindi hip hop",
        "punjabi pop", "hindi indie"
    ]
}


def get_genres_for_mood(mood: str) -> list:
    mood = mood.lower().strip()
    return MOOD_GENRE_MAPPING.get(mood, [])


def get_songs_for_mood(mood: str, limit: int = 10) -> list:
    """
    Retrieve actual songs from the dataset based on mood-related genres.
    """

    preferred_genres = get_genres_for_mood(mood)

    if not preferred_genres:
        return []

    recommendations = []

    for _, song in songs.iterrows():

        song_genres = [
            genre.strip().lower()
            for genre in str(song["genre"]).split(",")
        ]

        matched_genres = [
            genre for genre in preferred_genres
            if genre in song_genres
        ]

        if matched_genres:
            recommendations.append({
                "song_name": song["song_name"],
                "artist": song["artist"],
                "album": song["album"],
                "genre": song["genre"],
                "thumbnail": song["thumbnail"],
                "matched_genres": matched_genres
            })

        if len(recommendations) >= limit:
            break

    return recommendations

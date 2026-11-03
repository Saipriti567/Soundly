
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from backend.services.recommendation_service import (
    get_song_details,
    recommend_songs
)

from backend.services.mood_service import (
    get_songs_for_mood
)


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )


# --------------------------------------------------
# 2. INITIALIZE GEMINI CLIENT
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)

# Keep the model that worked in our previous test
MODEL_NAME = "gemini-3.6-flash"


# --------------------------------------------------
# 3. SIMILAR SONG RECOMMENDATION TOOL
# --------------------------------------------------

def find_similar_songs(song_name: str) -> str:
    """
    Find similar songs using Soundly's existing ML engine.
    """

    selected_song = get_song_details(song_name)

    if not selected_song:
        return json.dumps({
            "message": f"Song '{song_name}' was not found in the dataset."
        })

    recommendations = recommend_songs(song_name)

    result = {
        "selected_song": selected_song,
        "recommendations": recommendations
    }

    return json.dumps(result, ensure_ascii=False)


# --------------------------------------------------
# 4. MOOD-BASED MUSIC RECOMMENDATION TOOL
# --------------------------------------------------

def recommend_by_mood(mood: str) -> str:
    """
    Retrieve songs based on the user's detected mood.
    """

    mood = mood.lower().strip()

    valid_moods = [
        "sad",
        "happy",
        "romantic",
        "relaxed",
        "energetic",
        "motivated"
    ]

    if mood not in valid_moods:
        return json.dumps({
            "message": "Mood not supported.",
            "available_moods": valid_moods
        })

    songs_found = get_songs_for_mood(
        mood,
        limit=10
    )

    if not songs_found:
        return json.dumps({
            "message": f"No songs found for mood: {mood}"
        })

    result = {
        "detected_mood": mood,
        "total_songs": len(songs_found),
        "recommendations": songs_found
    }

    return json.dumps(result, ensure_ascii=False)


# --------------------------------------------------
# 5. GEMINI AI MUSIC ASSISTANT
# --------------------------------------------------


def generate_music_response(user_message: str, history: list = None) -> str:
    """
    Generate conversational music responses using Gemini,
    Soundly's ML recommendation engine and mood service.
    Supports short-term conversational memory.
    """

    system_instruction = """
    You are Soundly, an intelligent AI music assistant.

    Your responsibilities:
    1. Understand the user's music preferences and emotions.
    2. Help users discover suitable songs.
    3. Recommend songs using Soundly's ML recommendation tools.
    4. Explain recommendations in a friendly conversational style.

    TOOL USAGE RULES:

    SIMILAR SONG RECOMMENDATIONS:
    - For songs similar to a specific song, use find_similar_songs.
    - Only recommend songs returned by this tool.
    - Never invent song names or similarity scores.

    MOOD-BASED RECOMMENDATIONS:
    - For mood-based requests, use recommend_by_mood.
    - Supported moods: sad, happy, romantic, relaxed,
      energetic and motivated.
    - Only recommend songs returned by the tool.
    - Do not claim songs have verified emotional labels.

    CONVERSATIONAL MEMORY:
    - Use previous messages to understand follow-up questions.
    - Remember previously discussed songs and preferences.
    - Understand references such as "that song", "the second one"
      and "give me more like those".
    - Do not invent details that are absent from the conversation.

    GENERAL CONVERSATION:
    - Be friendly, helpful and concise.
    - Ask for clarification when necessary.

    IMPORTANT:
    Never pretend to retrieve songs from the dataset
    unless a recommendation tool has actually returned them.
    """

    contents = []

    # Include the previous conversation
    for message in (history or [])[-10:]:
        role = "model" if message["role"] == "assistant" else "user"

        contents.append({
            "role": role,
            "parts": [{"text": message["text"]}]
        })

    # Add the latest user message
    contents.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.7,
            max_output_tokens=1000,
            tools=[
                find_similar_songs,
                recommend_by_mood
            ]
        )
    )

    return response.text or "Sorry, I couldn't generate a response."

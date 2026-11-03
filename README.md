# 🎵 Soundly – AI-Powered Music Recommendation Assistant

Soundly is an AI-integrated music recommendation platform that combines Machine Learning and Generative AI to deliver personalised Bollywood music recommendations through an interactive conversational experience.

The platform uses a Machine Learning recommendation engine to identify similar songs and Google's Gemini AI to understand user requests, recommend music based on moods, and support contextual conversations.

## ✨ Features

- **Song Search:** Search Bollywood songs with case-insensitive matching and autocomplete suggestions.
- **Similar Song Recommendations:** Discover songs using a Machine Learning-based similarity engine.
- **AI Music Assistant:** Interact with Gemini AI through a conversational chat interface.
- **Mood-Based Recommendations:** Get music suggestions based on moods such as happy, sad, romantic, relaxed, energetic and motivated.
- **Conversational Memory:** Supports contextual follow-up questions using recent chat history.
- **AI Function Calling:** Gemini can invoke recommendation functions to retrieve relevant songs.
- **Interactive User Interface:** Modern music dashboard with song recommendations and an integrated AI assistant.

## 🛠️ Technology Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- JavaScript
- Lucide React

### Backend
- Python
- FastAPI
- Pydantic
- Uvicorn

### Machine Learning
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Hybrid Similarity-Based Recommendation

### Generative AI
- Google Gemini API
- Gemini Function Calling
- Prompt Engineering
- Conversational Context Handling

## 🧠 How Soundly Works

1. The user searches for a song or interacts with the AI assistant.
2. The FastAPI backend processes the request.
3. The Machine Learning engine retrieves similar songs using precomputed similarity data.
4. For conversational requests, Gemini interprets the user's intent and can call recommendation functions.
5. The backend returns the recommendations or AI-generated response.
6. The React frontend displays the results.

## 📁 Project Structure

```text
Soundly/
│
├── backend/
│   ├── core/
│   ├── routers/
│   │   ├── chat.py
│   │   ├── recommendation.py
│   │   └── auth.py
│   ├── services/
│   │   ├── gemini_service.py
│   │   ├── mood_service.py
│   │   └── recommendation_service.py
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── ml/
│   ├── build_model.py
│   └── recommendation_model.py
│
├── dataset/                 # Obtain dataset separately
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📊 Dataset and Model Setup

The original dataset and generated Machine Learning model files are not included in this repository because their redistribution licence has not been verified.

To run the recommendation engine:

1. Obtain a dataset that you are permitted to use.
2. Create a `dataset` folder in the project root.
3. Place the required CSV file inside it with the filename:

   `Bollywood_Songs_With_Album_Genre.csv`

4. From the project root, execute:

```bash
python ml/build_model.py
```

5. The script generates the required model files inside the `ml` folder:

   - `songs_df.pkl`
   - `hybrid_similarity.pkl`

These generated files are required by the recommendation service at runtime.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Saipriti567/Music_Recommendation_System.git
cd Music_Recommendation_System
```

### 2. Set Up the Python Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project root using `.env.example` as a reference.

Add your own Gemini API key locally:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your actual `.env` file or API key to GitHub. The `.env` file should remain private and local.

### 5. Start the Backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Frontend

Open another terminal:

```bash


const API_BASE_URL = "http://127.0.0.1:8000";

// Fetch all available songs
export async function getAllSongs() {
  const response = await fetch(`${API_BASE_URL}/recommend/songs`);

  if (!response.ok) {
    throw new Error("Unable to fetch songs");
  }

  return await response.json();
}

// Get recommendations for a selected song
export async function getRecommendations(songName) {
  const response = await fetch(
    `${API_BASE_URL}/recommend/${encodeURIComponent(songName)}`
  );

  if (!response.ok) {
    throw new Error("Unable to fetch recommendations");
  }

  return await response.json();
}

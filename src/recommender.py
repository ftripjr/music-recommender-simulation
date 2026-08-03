import csv
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from CSV, converting numeric fields to appropriate types."""
    songs = []
    with open(csv_path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            song = {
                'id': int(row['id']),
                'title': row['title'],
                'artist': row['artist'],
                'genre': row['genre'],
                'mood': row['mood'],
                'energy': float(row['energy']),
                'tempo_bpm': int(row['tempo_bpm']),
                'valence': float(row['valence']),
                'danceability': float(row['danceability']),
                'acousticness': float(row['acousticness'])
            }
            songs.append(song)
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score a song against user preferences, returning score and reasons."""
    reasons = []

    # Vibe check (mood/genre match)
    mood_match = user_prefs.get('mood', '').lower() == song.get('mood', '').lower() if 'mood' in user_prefs else False
    genre_match = user_prefs.get('genre', '').lower() == song.get('genre', '').lower() if 'genre' in user_prefs else False

    if mood_match and genre_match:
        vibes = 1.0
        reasons.append(f"Perfect vibe match: {song['mood']} mood & {song['genre']} genre (1.0)")
    elif mood_match or genre_match:
        vibes = 0.5
        matched = "mood" if mood_match else "genre"
        reasons.append(f"Partial vibe match: {matched} matches (0.5)")
    else:
        vibes = 0.0
        reasons.append(f"No vibe match")

    # Acoustics check
    likes_acoustic = user_prefs.get('likes_acoustic', False)
    if likes_acoustic:
        acoustics = song['acousticness']
        reasons.append(f"Acoustic preference: {acoustics:.2f} (likes raw music)")
    else:
        acoustics = 1 - song['acousticness']
        reasons.append(f"Acoustic preference: {acoustics:.2f} (prefers produced music)")

    # Energy match
    target_energy = user_prefs.get('energy') or user_prefs.get('target_energy')
    if target_energy is None:
        target_energy = 0.5

    energy = 1 - abs(song['energy'] - target_energy)
    reasons.append(f"Energy match: {energy:.2f} (target {target_energy}, song {song['energy']})")

    # Check if bonus fields (valence and danceability) are both present
    has_valence = 'valence' in user_prefs
    has_danceability = 'danceability' in user_prefs

    if has_valence and has_danceability:
        # Use all 5 fields formula
        valence = 1 - abs(song['valence'] - user_prefs['valence'])
        danceability = 1 - abs(song['danceability'] - user_prefs['danceability'])

        reasons.append(f"Valence match: {valence:.2f} (target {user_prefs['valence']}, song {song['valence']})")
        reasons.append(f"Danceability match: {danceability:.2f} (target {user_prefs['danceability']}, song {song['danceability']})")

        score = (vibes * 0.2) + (acoustics * 0.2) + (energy * 0.2) + (valence * 0.2) + (danceability * 0.2)
    else:
        # Use 3-field formula
        score = (vibes * 0.34) + (acoustics * 0.33) + (energy * 0.33)

    return (score, reasons)

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Score all songs and return top k recommendations with scores and reasons."""
    scored_songs = [
        (song, score, " | ".join(reasons))
        for song in songs
        for score, reasons in [score_song(user_prefs, song)]
    ]
    return sorted(scored_songs, key=lambda x: x[1], reverse=True)[:k]

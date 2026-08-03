# 🎵 Music Recommender Simulation

## Project Summary

Real world recommenders use collaborative filtering and content-based filtering to give users the next thing they want to see or hear. Spotify uses both collaborative filters by catching immediate signals from their users and combining it with content-based filters like the genre, mood, and other raw data about the song(s). This Recommender uses preferences given by the user to properly weigh each song's score and rank them in accordance with the user's preferences.

## How The System Works

The recommender uses a functional approach with three main functions:

1. **`load_songs(csv_path)`** — Loads song catalog from CSV, converting numeric fields to appropriate types (int for id/tempo, float for continuous values).

2. **`score_song(user_prefs, song)`** — Scores a single song against user preferences using a weighted formula based on these components:

   **Required fields:**
   - **Vibes match** (mood/genre): 1.0 if both match, 0.5 if one matches, 0.0 if neither
   - **Acoustics preference**: If user likes acoustic → `score = song.acousticness`, else → `score = 1 - song.acousticness`
   - **Energy diff**: `1 - abs(song.energy - user.energy)`

   **Optional bonus fields:**
   - **Valence diff**: `1 - abs(song.valence - user.valence)`
   - **Danceability diff**: `1 - abs(song.danceability - user.danceability)`

   **Score formula:**
   - If only required fields: `score = (vibes × 0.34) + (acoustics × 0.33) + (energy × 0.33)`
   - If all fields present: `score = (vibes × 0.2) + (acoustics × 0.2) + (energy × 0.2) + (valence × 0.2) + (danceability × 0.2)`

   Returns tuple of (score, reasons) where reasons is a list of human-readable scoring explanations.

3. **`recommend_songs(user_prefs, songs, k=5)`** — Scores all songs, sorts by score descending, and returns top k recommendations as tuples of (song, score, explanation).

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```md
Your Preferences:
  genre: pop
  mood: happy
  energy: 0.8

Top recommendations:

Sunrise City - Score: 0.93
Reasons:
  1. Perfect vibe match: happy mood & pop genre (1.0)
  2. Acoustic preference: 0.82 (prefers produced music)
  3. Energy match: 0.98 (target 0.8, song 0.82)

Rock My World - Score: 0.78
Reasons:
  1. Partial vibe match: genre matches (0.5)
  2. Acoustic preference: 0.94 (prefers produced music)
  3. Energy match: 0.92 (target 0.8, song 0.88)
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this




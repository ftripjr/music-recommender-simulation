# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- ~~Represent songs and a user "taste profile" as data~~
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

Real world recommenders use collaborative filtering and content-based filtering to give users the next thing they want to see or hear. Spotify uses both collaborative filters by catching immediate signals from their users and combining it with content-based filters like the genre, mood, and other raw data about the song(s). This recommender will focus on using the danceability, valence, and energy to recommend nice party music for its users.

## How The System Works

This Recommender uses preferences given by the user to properly weigh each song's score and rank them in accordance with the user's preferences. `Song`s use fields like energy, genre, mood, acoustic level/acousticness, valence and danceabililty to compare to the user's preferences. `UserProfile` stores preferences about music choice (genre, mood, energy, acoustic level, etc.) and uses these preferences to recommend songs to match songs with similar vibes. The `Recommender` computes scores for each song by weighing the user's preferences against the song's values, weighing fields based on their vibe relevance, and sorts the scores in descending order. Then returns the recommended songs based on the number of recommendations the users asks for, defaulting to top 5.

1. User declares preferences.

2. UserProfile creates a dictionary of the preferences.
```python
{
  # some needed preferences
  favorite_genre: str
  favorite_mood: str
  target_energy: float
  likes_acoustic: bool

  # optional preferences
  valence : float
  danceability : float
}
```

3. For EACH candidate song in catalog:
→ Calculate similarity_score (Scoring Rule)

(*required fields)
vibes_match:

- if both genre and mood match, score += 1 (weigh combo)
- else if song genre match user's preferred genre or song mood matches user's preferred mood, score += .5 
- else score remains the same

likes_acoustics:

- (1 - abs(user preferred acousticness - song acousticness))

energy diff = 1 -abs(song energy - user preferred energy)

(*bonus weights):

valence diff = 1 - abs(song valence - user's valence)
dance diff = 1 - abs(pref.dance - song dance)


**Final Score calculations:**

```python
# if bonus weights missing:
score = (vibes * 0.34) + (acoustics * 0.33) + (energy * 0.33)

# if bonus weights present:
score = (vibes * 0.2) + (acoustics * 0.2) + (energy * 0.2) + (valence * 0.2) + (dance * 0.2)
```

→ Store [song_id, score]

4. Sort all [song_id, score] pairs:

→ Ranking Rule: sort by score DESC

5. Return top-K (e.g., top 5 songs)

1) user gives prefs to recommender
2) store user preferences in userprofile
3) calculate the scores for every song in the library
4) sort the scores in descending order
5) return top k scores in score dictionary

The main fields used in this recommender's logic and scoring are genre, mood, acoustics, and energy, adding valence and dance with equal weight when present in preferences. The reasoning behind this is if the user presented it,  This recommender uses the values for these fields, weighs the present fields accordingly, and returns the recommender score for the library.

There are some slight biases to the genre and mood when both match, to the matched value if only one of the two vibe checkers matches, but if neither match, the bias leans more to acoustics and energy, which may be undesired. But at that point, the recommender won't return great matches anyway because of the vibes not being present in the library of songs.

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

```
# e.g.:
# User profile: genre=indie, mood=chill, energy=low
# Recommendations:
#   1. ...
#   2. ...
#   3. ...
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




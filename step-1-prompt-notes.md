# Recommendation Systems in Streaming Platforms

> Prompt: "Explain the difference between collaborative filtering and content-based filtering, explain how major streaming platforms (like Spotify or YouTube) predict what users will love next. Identify the main data types involved and metrics captured in these systems, such as likes, skips, playlists, tempo, or mood."

## Core Filtering Approaches

### Collaborative Filtering

Collaborative filtering operates on the principle that users who have agreed on past preferences will likely agree on future ones. It ignores content characteristics entirely and focuses on user-to-user or user-to-item patterns.

**How it works:**

- Finds users with similar taste to you based on their historical behavior
- Recommends items that similar users enjoyed but you haven't encountered yet
- Can be user-based ("find users like you, show what they liked") or item-based ("find songs similar users liked after hearing your favorites")

**Strengths:** Discovers unexpected gems; doesn't need to understand audio features; captures emerging trends

**Weaknesses:** Struggles with new users or items (cold-start problem); computationally expensive at scale; vulnerable to popularity bias

### Content-Based Filtering

Content-based filtering recommends items similar to what you've already liked by analyzing the actual properties of the content.

**How it works:**

- Extracts features from songs/videos (tempo, key, instrumentation, mood, artist genre)
- Measures similarity between items you liked and other items in the catalog
- Recommends items with high similarity scores

**Strengths:** Works for new users if you know their first preference; explains recommendations ("because you like upbeat pop"); no cold-start with new items once they're analyzed

**Weaknesses:** Limited serendipity; requires accurate feature extraction; users get stuck in narrow "lanes" of content

---

## How Spotify, YouTube, and Netflix Actually Combine Them

Modern streaming platforms use **hybrid systems** that blend both approaches with machine learning:

**Spotify's approach (simplified):**

1. **Immediate signals** (collaborative): "Users who skipped this also skipped that"
2. **Audio analysis**: Proprietary machine learning extracts features from raw audio (tempo, key, timbre, loudness)
3. **Contextual data**: Time of day, playlist context, artist relationships
4. **Ranking layer**: A final ML model scores candidates using all signals
5. **Personalization**: Each user gets a slightly different algorithm based on their listening patterns

**YouTube's approach:**

- Heavy reliance on collaborative signals (what videos similar viewers watch next)
- Uses metadata (tags, titles, descriptions) for initial content understanding
- Tracks watch time, rewatches, shares, and completion rates
- Incorporates "dwell time" (how long you hover on a video)
- Uses temporal patterns (what's trending now vs. evergreen content)

---

## Critical Data Types and Metrics

### User Behavior Signals

| Signal | Importance | What It Tells |
|--------|-----------|---------------|
| **Play** | Medium | General interest (but they might not finish) |
| **Skip** | High | Negative signal (stronger than no play) |
| **Completion Rate** | Very High | Did they actually like it? |
| **Replay/Rewatch** | Very High | Strong engagement & preference |
| **Like/Thumbs Up** | High | Explicit approval (rare but valuable) |
| **Add to Playlist** | Very High | Intentional curation for future use |
| **Share** | Very High | They want others to know about it |
| **Seek Behavior** | Medium | Did they skip around or listen linearly? |
| **Time Between Listens** | Medium | Is this a one-time listen or recurring? |

### Content Features (Audio/Video)

**Musical/Sonic Features:**

- **Tempo**: BPM (beats per minute)
- **Energy**: Intensity level (0-1 scale typically)
- **Danceability**: How suitable for dancing
- **Valence**: Musical positivity/mood (+upbeat vs. -melancholic)
- **Acousticness**: How "live" vs. produced
- **Instrumentalness**: Vocal presence
- **Key & Mode**: Musical key and major/minor
- **Loudness**: Average decibels

**Metadata:**

- Genre, artist, album
- Release date
- Artist popularity and collaborators
- Lyrics (sentiment analysis, topics)
- Instrumentation (drums, bass, synth, etc.)

**Contextual/Behavioral:**

- Time of day (upbeat in morning, mellow at night?)
- Day of week
- Seasons & holidays
- Weather correlations (rainy day → sad songs?)
- Device type
- Location/language

### Playlist-Level Signals

- **Playlist follower count**: Indicates collective validation
- **Playlist addition rate**: How quickly users add the song
- **Playlist skip rate**: Does it get removed or skipped?
- **Playlist context**: Workout playlist → high-energy; Study playlist → focus music
- **Playlist naming**: "Breakup Anthems" tells the algorithm mood intent

### Network Signals

- **Artist collaborations**: Artists who work together have overlapping audiences
- **Album sequence**: Songs listeners hear in sequence are implicitly similar
- **Listener overlap**: Shared listeners between songs/artists
- **Search history**: What are users looking for?

---

## How Predictions Actually Happen

### Example: Spotify Predicting Your Next Song

You just finished Adele's "Someone Like You." Here's what might happen:

1. **Collaborative Layer**: "100,000 users who finished 'Someone Like You' next played Taylor Swift's 'All Too Well' more than average. But you've listened to a lot of The Weeknd, so we'll weight that too."

2. **Content Layer**: Extract features: sad (valence: 0.1), slow tempo (55 BPM), acoustic piano. Search for other songs with similar emotional profiles in your taste zones.

3. **Context Layer**: It's 11 PM on a Thursday. Users who listen at this hour tend to prefer ambient/mellow music. Your history shows nighttime listening is more melancholic than daytime.

4. **Ranking**: Compile 500 candidate songs, score them across 50+ dimensions (how similar is it? how likely are you to finish? how likely to share? how fresh is it to you?), then return top 5.

5. **Diversification**: Don't return 5 nearly-identical songs. Mix the most similar with a slightly unexpected option (serendipity factor).

### The Cold-Start Problem (New Users)

When Spotify doesn't know you yet, it:

- Uses content-based features heavily ("You said you like rock → here's guitar-heavy music")
- Asks preference questions upfront
- Falls back to popularity ("Most users in Massachusetts like X")
- Monitors your first week intensely to build collaborative data

---

## Key Metrics Streaming Platforms Optimize

- **Click-through rate**: Did they click on the recommendation?
- **Completion rate**: Did they finish the song/video?
- **Return visits**: Did the recommendation encourage them to come back?
- **Playlist additions**: Did they save it?
- **Diversity**: Are we showing them variety or keeping them in filter bubbles?
- **Serendipity**: Are we helping users discover truly new things (hard to measure)?
- **Dwell time**: YouTube specifically measures how long you spend hovering over recommendations

---

## The Tension: Accuracy vs. Serendipity

There's a fundamental trade-off: purely optimizing for "what you'll click on" creates filter bubbles. Platforms inject controlled randomness to:

- Prevent boredom
- Discover new content
- Improve long-term retention (variety > narrow repetition)
- Reduce algorithmic bias

A good recommendation isn't just "accurate"—it's the right song at the right time.




# Why Both Are Needed

Scoring Rule (single song):

Converts "does this song match user taste?" into a number (0-1)
Without it: no way to know if song A fits better than song B
Foundation layer — every recommendation rests on this
Ranking Rule (list of songs):

Converts "here are 100 songs with scores" into "show these 10 in this order"
Scoring alone doesn't handle: ties, diversity, freshness, filtering, confidence thresholds
Without it: even perfect scores don't tell you which ones matter
Real example: User likes upbeat pop. Scoring says songs A, B, C all score 0.87. Ranking rule decides: "Show B first (highest confidence), then C (different artist for diversity), skip A (user just heard it)."

--- 

## Algorithm Recipe

1. Get user_profile from their last song:
   → Extract [genre, mood, energy, valence, danceability] vector

2. For EACH candidate song in catalog:
   → Calculate similarity_score (Scoring Rule)
   → Store [song_id, score]

3. Sort all [song_id, score] pairs:
   → Ranking Rule: sort by score DESC, filter score > 0.5

4. Return top-K (e.g., top 5 songs)

--- 

## Math-Based Scoring Rule
For one song (user preference vs. candidate song):


SCORING RULE:
score = (w_g × genre_match) 
       + (w_m × mood_match) 
       + (w_e × energy_sim) 
       + (w_v × valence_sim) 
       + (w_d × danceability_sim)

WHERE:

genre_match = 1.0 if genres match, else 0.0
mood_match = 1.0 if moods match, else 0.0

energy_sim = 1.0 - |user_energy - song_energy|
valence_sim = 1.0 - |user_valence - song_valence|
danceability_sim = 1.0 - |user_danceability - song_danceability|

Weights (sum to 1.0):
w_g = 0.30  (genre dominant)
w_m = 0.30  (mood dominant)
w_e = 0.15  (energy)
w_v = 0.15  (valence)
w_d = 0.10  (danceability)

Final score: 0.0 to 1.0
Example calculation:


User last played: Midnight Coding (LoRoom, lofi, chill)
→ user vector: [lofi, chill, energy=0.42, valence=0.56, danceability=0.62]

Candidate: Library Rain (Paper Lanterns, lofi, chill)
→ song vector: [lofi, chill, energy=0.35, valence=0.60, danceability=0.58]

Scoring:
- genre_match = 1.0 (both lofi)
- mood_match = 1.0 (both chill)
- energy_sim = 1.0 - |0.42 - 0.35| = 0.93
- valence_sim = 1.0 - |0.56 - 0.60| = 0.96
- danceability_sim = 1.0 - |0.62 - 0.58| = 0.96

score = (0.30 × 1.0) + (0.30 × 1.0) + (0.15 × 0.93) + (0.15 × 0.96) + (0.10 × 0.96)
      = 0.30 + 0.30 + 0.1395 + 0.144 + 0.096
      = 0.9695  ✓ Strong match (chill lofi to chill lofi)
Ranking Rule would then:

Score all songs in catalog
Filter score ≥ 0.5
Sort by score DESC
Return top 5
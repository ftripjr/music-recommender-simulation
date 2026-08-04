"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from src.recommender import load_songs, recommend_songs

def main() -> None:
    songs = load_songs("data/songs.csv") 
    
    # At least three distinct user profiles are created 
    
    # Starter example profile
    starter_user_prefs = {"genre": "pop", "mood": "happy", "energy": 0.8}
    recommendations = recommend_songs(starter_user_prefs, songs, k=5)
    print_recs(starter_user_prefs, recommendations)

    # high-tempo dance fan
    freddie_prefs = {"danceability" : 1.0, "genre": "funk", "mood" : "upbeat", "target_energy" : 0.95, "dance": 1.0}
    my_recommendations = recommend_songs(freddie_prefs, songs, k=3)
    print_recs(freddie_prefs, my_recommendations)

    # hip-hop fan
    b_boy_pref = {"genre": "hip-hop", "mood" : "upbeat", "target_energy" : 0.8}
    b_boy_recommendations = recommend_songs(freddie_prefs, songs, k=3)
    print_recs(b_boy_pref, b_boy_recommendations)

    # acoustic low-energy listener
    lofi_studier = {"genre": "lofi", "mood" : "relaxed", "target_energy" : 0.35}
    chill_recommendations = recommend_songs(lofi_studier, songs, k=2)
    print_recs(lofi_studier, chill_recommendations)

    # high energy mosh pit fan
    mosh_pit_prefs = {"genre": "rock", "mood" : "intense", "target_energy" : 0.95}
    pumped_recommendations = recommend_songs(mosh_pit_prefs, songs)
    print_recs(mosh_pit_prefs, pumped_recommendations)

def print_recs(user_prefs, recommendations):
    print("\nYour Preferences:")
    for key, value in user_prefs.items():
        print(f"  {key}: {value}")

    print("\nTop recommendations:\n")
    for rec in recommendations:
        song, score, explanation = rec
        print(f"{song['title']} - Score: {score:.2f}")
        print("Reasons:")
        for reason_num, reason in enumerate(explanation.split(" | "), 1):
            print(f"  {reason_num}. {reason}")
        print()

if __name__ == "__main__":
    main()

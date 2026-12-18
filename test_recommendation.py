from src.recommendation import recommend

def test_recommendations_match_mood():
    results = recommend("Happy", limit=5)
    assert len(results) == 5
    assert any(track["mood"] == "Happy" for track in results)

def test_genre_filter_prioritises_requested_genre():
    results = recommend("Energetic", genre="Afrobeats", limit=5)
    assert results[0]["genre"] == "Afrobeats"

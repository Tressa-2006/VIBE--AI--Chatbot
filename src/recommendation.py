from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "data" / "music_catalogue.csv"

def recommend(mood, genre="Any genre", artist="", energy="Any energy", limit=5):
    songs = pd.read_csv(CATALOGUE)
    songs["score"] = songs["mood"].apply(lambda value: 5 if value == mood else 0)
    if genre and genre != "Any genre":
        songs["score"] += songs["genre"].apply(lambda value: 3 if value == genre else 0)
    if artist.strip():
        songs["score"] += songs["artist"].str.contains(artist.strip(), case=False, na=False).astype(int) * 2
    if energy != "Any energy":
        target = int(energy)
        songs["score"] += 2 - (songs["energy"] - target).abs() * 0.5
    # Stable shuffle is avoided so repeated tests are reproducible.
    results = songs.sort_values(["score", "song"], ascending=[False, True]).head(limit)
    return results.drop(columns=["score"]).to_dict(orient="records")

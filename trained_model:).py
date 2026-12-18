
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

tracks = pd.read_csv(
    DATA_DIR / "tracks.csv",
    index_col=0,
    header=[0, 1, 2],
    nrows=5
)

features = pd.read_csv(
    DATA_DIR / "features.csv",
    index_col=0,
    header=[0, 1, 2],
    nrows=5
)

print("TRACKS DATASET")
print(tracks.shape)
print(tracks.head())

print("\nFEATURES DATASET")
print(features.shape)
print(features.head())

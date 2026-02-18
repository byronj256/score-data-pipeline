import pandas as pd

# Paths
SCORES_CSV = "data/scores.csv"
PLAYERS_CSV = "data/players.csv"
CLEAN_SCORES_CSV = "data/scores_clean.csv"

# clear_lamp mapping
CLEAR_LAMP_MAP = {
    "FAILED": 1,
    "EASY": 2,
    "CLEAR": 3,
    "HARD": 4,
    "FULLCOMBO": 5,
    "★FULLCOMBO": 6
}

# score_grade mapping
SCORE_GRADE_MAP = {
    "F": 1,
    "E": 2,
    "D": 3,
    "C": 4,
    "B": 5,
    "A": 6,
    "AA": 7,
    "AAA": 8
}



# Load CSVs
scores = pd.read_csv(SCORES_CSV)
players = pd.read_csv(PLAYERS_CSV)

# Filter out scores for unknown players
valid_players = set(players['player_id'])
scores = scores[scores['player_id'].isin(valid_players)]

# Map clear_lamp and score_grade to integers
scores['clear_lamp'] = scores['clear_lamp'].map(CLEAR_LAMP_MAP)
scores['score_grade'] = scores['score_grade'].map(SCORE_GRADE_MAP)

# Save cleaned CSV
scores.to_csv(CLEAN_SCORES_CSV, index=False)
print(f"Cleaned scores saved: {len(scores)} rows")
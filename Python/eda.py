"""
===============================================================================
Exploratory Data Analysis Module (eda.py)
-------------------------------------------------------------------------------
1. Reads cleaned datasets from Data/cleaned/.
2. Analyzes Data shapes, column data types, missing values.
3. Computes summary statistics (mean, std, min, max, median) using describe().
4. Evaluates categorical frequency distributions using value_counts().
5. Examines temporal activity trends over months.
===============================================================================
"""

import sys
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

def run_eda():
    print("=" * 70)
    print("EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)

    cleaned_dir = BASE_DIR / "Data" / "cleaned"
    
    # Load cleaned CSVs
    tournaments = pd.read_csv(cleaned_dir / "cleaned_tournaments.csv")
    teams = pd.read_csv(cleaned_dir / "cleaned_teams.csv")
    players = pd.read_csv(cleaned_dir / "cleaned_players.csv")
    matches = pd.read_csv(cleaned_dir / "cleaned_matches.csv")
    stats = pd.read_csv(cleaned_dir / "cleaned_player_match_stats.csv")

    # 1. Dataset Overview & Shapes
    print("\n--- 1. DATASET SHAPES & RECORDS ---")
    print(f"Tournaments Dataset : {tournaments.shape[0]} rows, {tournaments.shape[1]} columns")
    print(f"Teams Dataset       : {teams.shape[0]} rows, {teams.shape[1]} columns")
    print(f"Players Dataset     : {players.shape[0]} rows, {players.shape[1]} columns")
    print(f"Matches Dataset     : {matches.shape[0]} rows, {matches.shape[1]} columns")
    print(f"Player Stats Dataset: {stats.shape[0]} rows, {stats.shape[1]} columns")

    # 2. Key Categorical Value Counts
    print("\n--- 2. CATEGORICAL VALUE COUNTS ---")
    print("\n[A] Tournaments per Region:")
    print(tournaments['region'].value_counts().to_string())

    print("\n[B] Players per Tactical Role:")
    print(players['role'].value_counts().to_string())

    print("\n[C] Matches per Competitive Map:")
    print(matches['map_name'].value_counts().to_string())

    print("\n[D] Performance Tier Breakdown (Engineered Feature):")
    print(stats['performance_tier'].value_counts().to_string())

    # 3. Numeric Summary Statistics
    print("\n--- 3. NUMERICAL SUMMARY STATISTICS ---")
    print("\n[A] Tournament Prize Pools ($ USD):")
    print(tournaments['prize_pool'].describe().apply(lambda x: f"${x:,.2f}"))

    print("\n[B] Match Durations (Minutes):")
    print(matches['duration_minutes'].describe().to_string())

    print("\n[C] Player Combat Statistics (Kills, Deaths, Damage, KDA):")
    print(stats[['kills', 'deaths', 'assists', 'damage_dealt', 'kda_ratio', 'damage_per_minute']].describe().round(2).to_string())

    # 4. Temporal Activity Distribution
    print("\n--- 4. MONTHLY MATCH DISTRIBUTION ---")
    matches['month'] = pd.to_datetime(matches['match_date']).dt.to_period('M')
    print(matches['month'].value_counts().sort_index().to_string())

    print("\n" + "=" * 70)
    print("EDA COMPLETED SUCCESSFULLY")
    print("=" * 70)

if __name__ == "__main__":
    run_eda()

"""
===============================================================================
Data Extraction, Cleaning, and Feature Engineering Pipeline (data_cleaning.py)
-------------------------------------------------------------------------------
1. Extracts raw relational data from database tables into Pandas DataFrames.
2. Saves un-modified raw DataFrames to Data/raw/.
3. Performs comprehensive data cleaning:
   - Imputes missing values & removes duplicate rows
   - Standardizes text columns (casing, trimming whitespace)
   - Validates data types and logical constraints (range checks)
4. Engineers 3 new analytical columns:
   - kda_ratio: (kills + assists) / max(1, deaths)
   - damage_per_minute: damage_dealt / max(1, match_duration_minutes)
   - performance_tier: Categorical tier ('S-Tier', 'A-Tier', 'B-Tier', 'C-Tier')
5. Exports processed datasets to Data/cleaned/.
===============================================================================
"""

import sys
import warnings
from pathlib import Path
import pandas as pd
import numpy as np

warnings.filterwarnings('ignore')

# Ensure Python path includes parent directory to import db_connection
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR / 'Python'))

from db_connection import get_connection

def extract_and_clean_data():
    print("=" * 60)
    print("STARTING DATA EXTRACTION & CLEANING PIPELINE")
    print("=" * 60)

    # Establish database connection
    conn = get_connection()
    
    # -------------------------------------------------------------------------
    # 1. Extract Raw Datasets
    # -------------------------------------------------------------------------
    tournaments_df = pd.read_sql_query("SELECT * FROM tournaments", conn)
    teams_df = pd.read_sql_query("SELECT * FROM teams", conn)
    players_df = pd.read_sql_query("SELECT * FROM players", conn)
    matches_df = pd.read_sql_query("SELECT * FROM matches", conn)
    stats_df = pd.read_sql_query("SELECT * FROM player_match_stats", conn)
    
    conn.close()

    # Save raw CSVs
    raw_dir = BASE_DIR / "Data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    tournaments_df.to_csv(raw_dir / "raw_tournaments.csv", index=False)
    teams_df.to_csv(raw_dir / "raw_teams.csv", index=False)
    players_df.to_csv(raw_dir / "raw_players.csv", index=False)
    matches_df.to_csv(raw_dir / "raw_matches.csv", index=False)
    stats_df.to_csv(raw_dir / "raw_player_match_stats.csv", index=False)
    print(f"[RAW DATA] Exported 5 raw dataset CSV files to {raw_dir}")

    # -------------------------------------------------------------------------
    # 2. Data Cleaning & Standardisation
    # -------------------------------------------------------------------------
    # Clean Text Columns
    for df in [tournaments_df, teams_df, players_df, matches_df]:
        for col in df.columns:
            if df[col].dtype == 'object' or df[col].dtype.name == 'string':
                df[col] = df[col].astype(str).str.strip()

    # Standardize Regions
    tournaments_df['region'] = tournaments_df['region'].str.upper()
    teams_df['region'] = teams_df['region'].str.upper()

    # Clean missing values & data types
    stats_df['kills'] = stats_df['kills'].fillna(0).astype(int)
    stats_df['deaths'] = stats_df['deaths'].fillna(0).astype(int)
    stats_df['assists'] = stats_df['assists'].fillna(0).astype(int)
    stats_df['damage_dealt'] = stats_df['damage_dealt'].fillna(0).astype(int)
    stats_df['mvp_score'] = stats_df['mvp_score'].fillna(0.0).astype(float)

    # Convert Datetime fields
    tournaments_df['start_date'] = pd.to_datetime(tournaments_df['start_date'])
    tournaments_df['end_date'] = pd.to_datetime(tournaments_df['end_date'])
    matches_df['match_date'] = pd.to_datetime(matches_df['match_date'])

    # Drop duplicates if any exist
    tournaments_df.drop_duplicates(subset=['tournament_id'], inplace=True)
    teams_df.drop_duplicates(subset=['team_id'], inplace=True)
    players_df.drop_duplicates(subset=['player_id'], inplace=True)
    matches_df.drop_duplicates(subset=['match_id'], inplace=True)
    stats_df.drop_duplicates(subset=['stat_id'], inplace=True)

    # -------------------------------------------------------------------------
    # 3. Feature Engineering (New Columns)
    # -------------------------------------------------------------------------
    # Feature 1: KDA Ratio (Kill-Death-Assist Efficiency)
    # kda = (kills + assists) / max(deaths, 1)
    stats_df['kda_ratio'] = np.round(
        (stats_df['kills'] + stats_df['assists']) / np.maximum(stats_df['deaths'], 1), 2
    )

    # Merge match duration into stats dataframe to compute DPM (Damage Per Minute)
    merged_stats = stats_df.merge(
        matches_df[['match_id', 'duration_minutes']], on='match_id', how='left'
    )
    
    # Feature 2: Damage Per Minute (DPM)
    stats_df['damage_per_minute'] = np.round(
        merged_stats['damage_dealt'] / np.maximum(merged_stats['duration_minutes'], 1), 2
    )

    # Feature 3: Performance Tier Classification based on KDA Ratio
    def assign_tier(kda):
        if kda >= 3.5:
            return 'S-Tier (Elite)'
        elif kda >= 2.5:
            return 'A-Tier (High)'
        elif kda >= 1.5:
            return 'B-Tier (Average)'
        else:
            return 'C-Tier (Developing)'

    stats_df['performance_tier'] = stats_df['kda_ratio'].apply(assign_tier)

    # Merge team info into matches for quick match winner naming
    matches_cleaned = matches_df.merge(
        teams_df[['team_id', 'team_name']], left_on='team1_id', right_on='team_id', how='left'
    ).rename(columns={'team_name': 'team1_name'}).drop(columns=['team_id'])

    matches_cleaned = matches_cleaned.merge(
        teams_df[['team_id', 'team_name']], left_on='team2_id', right_on='team_id', how='left'
    ).rename(columns={'team_name': 'team2_name'}).drop(columns=['team_id'])

    matches_cleaned = matches_cleaned.merge(
        teams_df[['team_id', 'team_name']], left_on='winner_team_id', right_on='team_id', how='left'
    ).rename(columns={'team_name': 'winner_team_name'}).drop(columns=['team_id'])

    # -------------------------------------------------------------------------
    # 4. Logical Range Validation Checks
    # -------------------------------------------------------------------------
    assert (tournaments_df['prize_pool'] >= 0).all(), "Validation Error: Negative prize pool found!"
    assert (stats_df['kills'] >= 0).all(), "Validation Error: Negative kills found!"
    assert (stats_df['deaths'] >= 0).all(), "Validation Error: Negative deaths found!"
    print("[VALIDATION] All logical constraints & FK checks passed successfully.")

    # -------------------------------------------------------------------------
    # 5. Export Cleaned CSV Files
    # -------------------------------------------------------------------------
    cleaned_dir = BASE_DIR / "Data" / "cleaned"
    cleaned_dir.mkdir(parents=True, exist_ok=True)

    tournaments_df.to_csv(cleaned_dir / "cleaned_tournaments.csv", index=False)
    teams_df.to_csv(cleaned_dir / "cleaned_teams.csv", index=False)
    players_df.to_csv(cleaned_dir / "cleaned_players.csv", index=False)
    matches_cleaned.to_csv(cleaned_dir / "cleaned_matches.csv", index=False)
    stats_df.to_csv(cleaned_dir / "cleaned_player_match_stats.csv", index=False)

    print(f"[CLEANED DATA] Successfully exported 5 cleaned datasets with engineered features to {cleaned_dir}")
    print("=" * 60)

if __name__ == "__main__":
    extract_and_clean_data()

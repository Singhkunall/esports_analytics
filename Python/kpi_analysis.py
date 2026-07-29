"""
===============================================================================
Key Performance Indicator (KPI) Analysis Pipeline (kpi_analysis.py)
-------------------------------------------------------------------------------
1. Computes 8 core business KPIs from cleaned e-sports analytics datasets.
2. Generates structured summary DataFrames for executive decision making.
3. Exports calculated metrics to CSV files in Output/Results/.
===============================================================================
"""

import sys
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

def calculate_kpis():
    print("=" * 70)
    print("COMPUTING BUSINESS KEY PERFORMANCE INDICATORS (KPIs)")
    print("=" * 70)

    cleaned_dir = BASE_DIR / "Data" / "cleaned"
    results_dir = BASE_DIR / "Output" / "Results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Load cleaned datasets
    tournaments = pd.read_csv(cleaned_dir / "cleaned_tournaments.csv")
    teams = pd.read_csv(cleaned_dir / "cleaned_teams.csv")
    players = pd.read_csv(cleaned_dir / "cleaned_players.csv")
    matches = pd.read_csv(cleaned_dir / "cleaned_matches.csv")
    stats = pd.read_csv(cleaned_dir / "cleaned_player_match_stats.csv")

    # -------------------------------------------------------------------------
    # KPI Calculation Logic
    # -------------------------------------------------------------------------

    # KPI 1: Total Tournament Prize Pool Distributed
    total_prize_pool = tournaments['prize_pool'].sum()

    # KPI 2: Team Performance & Win Rates
    team_stats = []
    for _, team in teams.iterrows():
        t_id = team['team_id']
        t_name = team['team_name']
        t_region = team['region']
        
        # Matches played where team was team1 or team2
        t_matches = matches[(matches['team1_id'] == t_id) | (matches['team2_id'] == t_id)]
        matches_played = len(t_matches)
        wins = len(matches[matches['winner_team_id'] == t_id])
        losses = matches_played - wins
        win_rate = round((wins / matches_played * 100), 2) if matches_played > 0 else 0.0

        team_stats.append({
            'team_id': t_id,
            'team_name': t_name,
            'region': t_region,
            'matches_played': matches_played,
            'wins': wins,
            'losses': losses,
            'win_rate_pct': win_rate
        })

    team_df = pd.DataFrame(team_stats).sort_values(by='win_rate_pct', ascending=False)
    top_team = team_df.iloc[0]

    # KPI 3: League Average Player KDA Ratio
    avg_league_kda = round(stats['kda_ratio'].mean(), 2)

    # KPI 4: Most Active Region
    busiest_region = tournaments['region'].value_counts().idxmax()
    region_match_count = tournaments['region'].value_counts().max()

    # KPI 5: Top MVP & Combat Leader
    player_summary = stats.groupby('player_id').agg(
        total_kills=('kills', 'sum'),
        total_damage=('damage_dealt', 'sum'),
        avg_kda=('kda_ratio', 'mean'),
        avg_mvp_score=('mvp_score', 'mean'),
        mvp_count=('mvp_score', lambda x: (x >= 9.0).sum()),
        matches_played=('match_id', 'count')
    ).reset_index()

    player_summary = player_summary.merge(
        players[['player_id', 'nickname', 'role', 'team_id']], on='player_id', how='left'
    ).merge(
        teams[['team_id', 'team_name']], on='team_id', how='left'
    )

    player_summary['avg_kda'] = player_summary['avg_kda'].round(2)
    player_summary['avg_mvp_score'] = player_summary['avg_mvp_score'].round(2)

    mvp_player = player_summary.sort_values(by=['mvp_count', 'avg_kda'], ascending=False).iloc[0]

    # KPI 6: Peak Activity Month
    matches['match_month'] = pd.to_datetime(matches['match_date']).dt.strftime('%Y-%m')
    monthly_trend = matches.groupby('match_month').agg(
        total_matches=('match_id', 'count'),
        avg_duration=('duration_minutes', 'mean')
    ).reset_index()
    monthly_trend['avg_duration'] = monthly_trend['avg_duration'].round(1)

    peak_month_row = monthly_trend.sort_values(by='total_matches', ascending=False).iloc[0]

    # KPI 7: Average Duration by Format
    format_duration = matches.groupby('format_type')['duration_minutes'].mean().round(1).to_dict()

    # KPI 8: Rivalry / Outlier Analysis (Highest Win Rate Team Matchup)
    # Find match pair with most games played
    matches['pair_key'] = matches.apply(
        lambda r: "-vs-".join(sorted([r['team1_name'], r['team2_name']])), axis=1
    )
    rivalry = matches['pair_key'].value_counts().idxmax()
    rivalry_count = matches['pair_key'].value_counts().max()

    # -------------------------------------------------------------------------
    # Consolidate KPI Summary Table
    # -------------------------------------------------------------------------
    kpi_list = [
        {"KPI_Name": "Total Tournament Prize Pool Distributed", "KPI_Value": f"${total_prize_pool:,.2f}", "Category": "Financial"},
        {"KPI_Name": "Top Performing Team", "KPI_Value": f"{top_team['team_name']} ({top_team['win_rate_pct']}% Win Rate)", "Category": "Team Performance"},
        {"KPI_Name": "League Average KDA Ratio", "KPI_Value": str(avg_league_kda), "Category": "Player Efficiency"},
        {"KPI_Name": "Most Active Tournament Region", "KPI_Value": f"{busiest_region} ({region_match_count} Tournaments)", "Category": "Regional Activity"},
        {"KPI_Name": "League MVP Player", "KPI_Value": f"{mvp_player['nickname']} ({mvp_player['team_name']} - {mvp_player['mvp_count']} MVPs)", "Category": "Individual Excellence"},
        {"KPI_Name": "Peak Activity Month", "KPI_Value": f"{peak_month_row['match_month']} ({peak_month_row['total_matches']} Matches)", "Category": "Seasonal Trend"},
        {"KPI_Name": "Avg Duration (Best-of-3)", "KPI_Value": f"{format_duration.get('BO3', 0)} mins", "Category": "Operations"},
        {"KPI_Name": "Avg Duration (Best-of-5)", "KPI_Value": f"{format_duration.get('BO5', 0)} mins", "Category": "Operations"},
        {"KPI_Name": "Top Head-to-Head Rivalry", "KPI_Value": f"{rivalry} ({rivalry_count} Matches)", "Category": "Fan Engagement"}
    ]

    kpi_df = pd.DataFrame(kpi_list)

    # -------------------------------------------------------------------------
    # Save Results CSVs
    # -------------------------------------------------------------------------
    kpi_df.to_csv(results_dir / "kpi_summary.csv", index=False)
    team_df.to_csv(results_dir / "team_leaderboard.csv", index=False)
    player_summary.to_csv(results_dir / "player_performance_metrics.csv", index=False)
    monthly_trend.to_csv(results_dir / "monthly_activity_trend.csv", index=False)

    print(f"\n[KPI SUMMARY TABLE]")
    print(kpi_df.to_string(index=False))

    print(f"\n[OUTPUT] Exported 4 KPI result tables to {results_dir}")
    print("=" * 70)

if __name__ == "__main__":
    calculate_kpis()

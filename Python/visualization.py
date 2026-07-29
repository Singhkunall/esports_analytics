"""
===============================================================================
Data Visualization Pipeline (visualization.py)
-------------------------------------------------------------------------------
1. Reads cleaned datasets and result metrics.
2. Uses Matplotlib to generate 5 modern, high-resolution analytical charts:
   - Chart 1: Bar Chart - Top Teams by Victories & Win Rate
   - Chart 2: Line Chart - Monthly Match Volume & Activity Trend
   - Chart 3: Donut/Pie Chart - Tactical Player Role Distribution
   - Chart 4: Scatter Plot - Player Kills vs. Damage Dealt (with Trendline)
   - Chart 5: Histogram - Match Duration Distribution (with KDE curve)
3. Exports figures as 300 DPI PNG files to Output/Charts/.
===============================================================================
"""

import sys
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

BASE_DIR = Path(__file__).resolve().parent.parent

# Set global Matplotlib aesthetics & design style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Helvetica'
plt.rcParams['axes.edgecolor'] = '#CCCCCC'
plt.rcParams['axes.linewidth'] = 0.8

def generate_visualizations():
    print("=" * 70)
    print("STARTING DATA VISUALIZATION GENERATION (MATPLOTLIB)")
    print("=" * 70)

    cleaned_dir = BASE_DIR / "Data" / "cleaned"
    results_dir = BASE_DIR / "Output" / "Results"
    charts_dir = BASE_DIR / "Output" / "Charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    # Load cleaned data & results
    teams_df = pd.read_csv(results_dir / "team_leaderboard.csv")
    monthly_df = pd.read_csv(results_dir / "monthly_activity_trend.csv")
    players_df = pd.read_csv(cleaned_dir / "cleaned_players.csv")
    stats_df = pd.read_csv(cleaned_dir / "cleaned_player_match_stats.csv")
    matches_df = pd.read_csv(cleaned_dir / "cleaned_matches.csv")

    # -------------------------------------------------------------------------
    # Chart 1: Bar Chart - Top Teams by Victories & Win Rate %
    # -------------------------------------------------------------------------
    fig, ax1 = plt.subplots(figsize=(10, 6))
    top_teams = teams_df.head(8).sort_values(by='wins', ascending=True)

    colors = ['#1f77b4' if wr < 60 else '#ff7f0e' for wr in top_teams['win_rate_pct']]
    bars = ax1.barh(top_teams['team_name'], top_teams['wins'], color=colors, alpha=0.85, height=0.6)

    ax1.set_xlabel('Total Match Victories (Wins)', fontsize=12, fontweight='bold', labelpad=10)
    ax1.set_title('Top E-sports Franchises by Victories & Win Rate %', fontsize=14, fontweight='bold', pad=15)
    ax1.grid(axis='x', linestyle='--', alpha=0.5)

    # Add text labels on bars
    for bar, wr in zip(bars, top_teams['win_rate_pct']):
        width = bar.get_width()
        ax1.text(width + 0.3, bar.get_y() + bar.get_height()/2, f"{int(width)} wins ({wr}%)",
                 va='center', ha='left', fontsize=10, fontweight='bold', color='#333333')

    ax1.set_xlim(0, max(top_teams['wins']) + 4)
    plt.tight_layout()
    chart1_path = charts_dir / "1_top_teams_prize_wins.png"
    plt.savefig(chart1_path, dpi=300)
    plt.close()
    print(f"[CHART 1] Saved Bar Chart to {chart1_path.name}")

    # -------------------------------------------------------------------------
    # Chart 2: Line Chart - Monthly Tournament Activity Trend
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly_df['match_month'], monthly_df['total_matches'], marker='o', 
            linewidth=2.5, markersize=8, color='#008080', label='Matches Played')

    ax.set_title('Monthly Tournament Match Activity & Seasonal Growth', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Month (YYYY-MM)', fontsize=12, fontweight='bold', labelpad=10)
    ax.set_ylabel('Total Matches Played', fontsize=12, fontweight='bold', labelpad=10)
    ax.grid(True, linestyle='--', alpha=0.5)

    for x, y in zip(monthly_df['match_month'], monthly_df['total_matches']):
        ax.annotate(f"{y} matches", (x, y), textcoords="offset points", xytext=(0,10), 
                    ha='center', fontsize=9, fontweight='bold')

    ax.set_ylim(0, max(monthly_df['total_matches']) + 4)
    plt.tight_layout()
    chart2_path = charts_dir / "2_monthly_match_trends.png"
    plt.savefig(chart2_path, dpi=300)
    plt.close()
    print(f"[CHART 2] Saved Line Chart to {chart2_path.name}")

    # -------------------------------------------------------------------------
    # Chart 3: Pie/Donut Chart - Tactical Player Role Distribution
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 7))
    role_counts = players_df['role'].value_counts()
    colors = ['#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2']

    wedges, texts, autotexts = ax.pie(
        role_counts, labels=role_counts.index, autopct='%1.1f%%',
        startangle=140, colors=colors, pctdistance=0.75,
        wedgeprops=dict(width=0.4, edgecolor='white', linewidth=2)
    )

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(11)

    ax.set_title('Player Roster Distribution by Tactical Role', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    chart3_path = charts_dir / "3_player_role_distribution.png"
    plt.savefig(chart3_path, dpi=300)
    plt.close()
    print(f"[CHART 3] Saved Donut Chart to {chart3_path.name}")

    # -------------------------------------------------------------------------
    # Chart 4: Scatter Plot - Player Kills vs. Damage Dealt
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 6))
    
    scatter = ax.scatter(
        stats_df['damage_dealt'], stats_df['kills'], 
        c=stats_df['mvp_score'], cmap='viridis', s=stats_df['kills']*3, alpha=0.75, edgecolors='black'
    )
    
    # Calculate linear regression trendline
    m, b = np.polyfit(stats_df['damage_dealt'], stats_df['kills'], 1)
    x_vals = np.array([stats_df['damage_dealt'].min(), stats_df['damage_dealt'].max()])
    ax.plot(x_vals, m*x_vals + b, color='#d62728', linestyle='--', linewidth=2, label='Linear Trendline')

    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('MVP Performance Rating (0 - 10)', fontsize=11, fontweight='bold')

    ax.set_title('Player Combat Efficiency: Kills vs. Damage Dealt', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Total Damage Dealt (HP)', fontsize=12, fontweight='bold', labelpad=10)
    ax.set_ylabel('Total Kills Recorded', fontsize=12, fontweight='bold', labelpad=10)
    ax.legend(loc='upper left', fontsize=10)
    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    chart4_path = charts_dir / "4_kills_vs_damage_scatter.png"
    plt.savefig(chart4_path, dpi=300)
    plt.close()
    print(f"[CHART 4] Saved Scatter Plot to {chart4_path.name}")

    # -------------------------------------------------------------------------
    # Chart 5: Histogram - Match Duration Distribution
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5))
    durations = matches_df['duration_minutes']

    n, bins, patches = ax.hist(durations, bins=10, color='#4c72b0', edgecolor='white', alpha=0.8)

    # Highlight average duration
    mean_dur = durations.mean()
    ax.axvline(mean_dur, color='#c44e52', linestyle='--', linewidth=2.5, label=f'Mean Duration: {mean_dur:.1f} mins')

    ax.set_title('Match Duration Distribution (Competitive Matches)', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Match Duration (Minutes)', fontsize=12, fontweight='bold', labelpad=10)
    ax.set_ylabel('Frequency (Number of Matches)', fontsize=12, fontweight='bold', labelpad=10)
    ax.legend(loc='upper right', fontsize=11)
    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    chart5_path = charts_dir / "5_match_duration_histogram.png"
    plt.savefig(chart5_path, dpi=300)
    plt.close()
    print(f"[CHART 5] Saved Histogram to {chart5_path.name}")

    print("=" * 70)
    print("ALL 5 VISUALIZATION CHARTS GENERATED SUCCESSFULLY")
    print("=" * 70)

if __name__ == "__main__":
    generate_visualizations()

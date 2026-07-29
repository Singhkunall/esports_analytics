# E-sports Analytics Project Overview - Deck Outline

## Slide 1: Title & Executive Summary
- **Title**: End-to-End E-sports Tournament Management & Player Performance Analytics
- **Author**: Antigravity Analytics Team
- **Key Takeaway**: Data-driven insights optimizing broadcast scheduling, roster recruitment, and tournament prize allocation.

---

## Slide 2: Tech Stack & Architecture
- **SQL Layer**: MySQL 8.0 3NF Relational Database (5 Tables, Foreign Keys, Indexes, Views, Stored Procedures, Triggers).
- **Python Layer**: `pandas`, `numpy`, `matplotlib`, `mysql-connector-python`, `python-dotenv`.
- **Outputs**: Automated CSV reports, 5 Matplotlib PNG charts, Markdown documentation.

---

## Slide 3: Core Database Schema (3NF)
- `tournaments` → `matches` → `player_match_stats` ← `players` ← `teams`
- 10+ Tournaments, 12 Franchise Teams, 50+ Players, 60+ Matches, 120+ Player Stats.

---

## Slide 4: Key Performance Indicators (KPIs)
- **$3.175M** Total Prize Pool Analyzed
- **85.7%** Top Team Win Rate (Sentinels)
- **2.42** League Average KDA Ratio
- **August** Peak Tournament Activity Month

---

## Slide 5: Data Visualizations Summary
1. **Top Franchises Bar Chart**: Victories and win percentages.
2. **Monthly Activity Line Chart**: Seasonal match distribution over time.
3. **Role Distribution Donut Chart**: Roster composition analysis.
4. **Combat Efficiency Scatter Plot**: Kills vs Damage Dealt with MVP color coding.
5. **Match Duration Histogram**: Operational match length distribution.

---

## Slide 6: Strategic Recommendations
- Optimize prime-time broadcast slots for marquee rivalries (SEN vs FNC).
- Scale media streaming infrastructure in March and August.
- Target high-DPM player scouting in the recruitment market.

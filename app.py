"""
===============================================================================
E-sports Tournament Management System And Tournament Performance & Player Analytics
-------------------------------------------------------------------------------
Tech Stack: Streamlit, MySQL (mysql-connector-python/pymysql), Pandas, NumPy, Plotly
===============================================================================
"""

import os
import sqlite3
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Streamlit Page Configuration
st.set_page_config(
    page_title="E-sports Tournament Management System & Analytics",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Monochromatic Enterprise Styling (Shadcn / Linear Minimalist Style)
st.markdown("""
    <style>
    .main {
        background-color: #09090b;
        color: #fafafa;
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background-color: #09090b;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #121215;
        padding: 6px;
        border-radius: 8px;
        border: 1px solid #27272a;
    }
    .stTabs [data-baseweb="tab"] {
        height: 44px;
        background-color: transparent;
        border-radius: 6px;
        color: #a1a1aa;
        font-weight: 600;
        padding: 0 18px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetricValue"] {
        font-size: 26px;
        font-weight: 800;
        color: #ffffff;
    }
    div[data-testid="stMetric"] {
        background-color: #121215;
        border: 1px solid #27272a;
        padding: 16px;
        border-radius: 8px;
    }
    .sql-code-block {
        background-color: #000000;
        border: 1px solid #27272a;
        padding: 10px;
        border-radius: 6px;
        font-family: monospace;
        font-size: 12px;
        color: #a1a1aa;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 1. DATABASE CONNECTION & AUTOMATED SETUP MODULE (MySQL + SQLite Fallback)
# -----------------------------------------------------------------------------

def get_mysql_connection(db_host, db_user, db_pass, db_name, db_port):
    """Attempts connecting to MySQL database server."""
    try:
        import mysql.connector
        conn = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            port=int(db_port),
            connect_timeout=3
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name};")
        cursor.execute(f"USE {db_name};")
        return conn, "MySQL Database Server"
    except Exception as e:
        return None, str(e)

def get_sqlite_fallback():
    """Fallback to embedded SQLite engine if MySQL daemon is unreachable."""
    db_path = "esports_db.sqlite"
    conn = sqlite3.connect(db_path, check_same_thread=False)
    return conn, "Local Embedded SQLite Engine"

def initialize_database(conn, engine_type):
    """Automated setup block creating relational tables if they do not exist."""
    cursor = conn.cursor()

    if "MySQL" in engine_type:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS teams (
            Team_ID INT AUTO_INCREMENT PRIMARY KEY,
            Team_Name VARCHAR(100) NOT NULL UNIQUE,
            Region VARCHAR(50) NOT NULL,
            Coach VARCHAR(100) NOT NULL
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            Player_ID INT AUTO_INCREMENT PRIMARY KEY,
            Player_Name VARCHAR(100) NOT NULL UNIQUE,
            Team_ID INT NOT NULL,
            Role VARCHAR(50) NOT NULL,
            Age INT NOT NULL,
            Total_Earnings DECIMAL(12,2) DEFAULT 0.00,
            FOREIGN KEY (Team_ID) REFERENCES teams(Team_ID) ON DELETE CASCADE
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tournaments (
            Tournament_ID INT AUTO_INCREMENT PRIMARY KEY,
            Tournament_Name VARCHAR(100) NOT NULL,
            Game_Title VARCHAR(50) NOT NULL,
            Start_Date DATE NOT NULL,
            Prize_Pool DECIMAL(12,2) NOT NULL
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS match_performance (
            Match_ID INT AUTO_INCREMENT PRIMARY KEY,
            Tournament_ID INT NOT NULL,
            Player_ID INT NOT NULL,
            Kills INT NOT NULL DEFAULT 0,
            Deaths INT NOT NULL DEFAULT 0,
            Assists INT NOT NULL DEFAULT 0,
            Damage_Dealt INT NOT NULL DEFAULT 0,
            Headshot_Percentage DECIMAL(5,2) DEFAULT 0.00,
            Match_Result VARCHAR(10) NOT NULL,
            FOREIGN KEY (Tournament_ID) REFERENCES tournaments(Tournament_ID) ON DELETE CASCADE,
            FOREIGN KEY (Player_ID) REFERENCES players(Player_ID) ON DELETE CASCADE
        );
        """)
    else:
        cursor.executescript("""
        CREATE TABLE IF NOT EXISTS teams (
            Team_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Team_Name TEXT NOT NULL UNIQUE,
            Region TEXT NOT NULL,
            Coach TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS players (
            Player_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Player_Name TEXT NOT NULL UNIQUE,
            Team_ID INTEGER NOT NULL,
            Role TEXT NOT NULL,
            Age INTEGER NOT NULL,
            Total_Earnings REAL DEFAULT 0.00,
            FOREIGN KEY (Team_ID) REFERENCES teams(Team_ID)
        );

        CREATE TABLE IF NOT EXISTS tournaments (
            Tournament_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Tournament_Name TEXT NOT NULL,
            Game_Title TEXT NOT NULL,
            Start_Date TEXT NOT NULL,
            Prize_Pool REAL NOT NULL
        );

        CREATE TABLE IF NOT EXISTS match_performance (
            Match_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Tournament_ID INTEGER NOT NULL,
            Player_ID INTEGER NOT NULL,
            Kills INTEGER NOT NULL DEFAULT 0,
            Deaths INTEGER NOT NULL DEFAULT 0,
            Assists INTEGER NOT NULL DEFAULT 0,
            Damage_Dealt INTEGER NOT NULL DEFAULT 0,
            Headshot_Percentage REAL DEFAULT 0.00,
            Match_Result TEXT NOT NULL,
            FOREIGN KEY (Tournament_ID) REFERENCES tournaments(Tournament_ID),
            FOREIGN KEY (Player_ID) REFERENCES players(Player_ID)
        );
        """)

    conn.commit()

    check_df = pd.read_sql_query("SELECT COUNT(*) as cnt FROM teams;", conn)
    if check_df.iloc[0]['cnt'] == 0:
        seed_database(conn)

def seed_database(conn):
    """Populates seed data if database is empty."""
    cursor = conn.cursor()

    teams_data = [
        ('Sentinels', 'NA', 'Kaplan'),
        ('Fnatic', 'EU', 'Elmapuddy'),
        ('Paper Rex', 'APAC', 'alecks'),
        ('G2 Esports', 'NA', 'JoshRT'),
        ('Team Liquid', 'EU', 'eMIL')
    ]
    for name, reg, coach in teams_data:
        try:
            cursor.execute("INSERT INTO teams (Team_Name, Region, Coach) VALUES (%s, %s, %s);", (name, reg, coach))
        except Exception:
            cursor.execute("INSERT INTO teams (Team_Name, Region, Coach) VALUES (?, ?, ?);", (name, reg, coach))

    tournaments_data = [
        ('Masters Kickoff Americas', 'Valorant', '2025-01-15', 250000.00),
        ('EMEA Masters Berlin', 'Valorant', '2025-02-01', 300000.00),
        ('Pacific Showdown Tokyo', 'Valorant', '2025-02-20', 200000.00),
        ('Global Champions Tokyo', 'Valorant', '2025-03-15', 1000000.00),
        ('BGMI Pro League 2025', 'BGMI', '2025-04-10', 150000.00),
        ('CS2 Major Shanghai', 'CS2', '2025-05-05', 1250000.00)
    ]
    for name, game, sdate, prize in tournaments_data:
        try:
            cursor.execute("INSERT INTO tournaments (Tournament_Name, Game_Title, Start_Date, Prize_Pool) VALUES (%s, %s, %s, %s);", (name, game, sdate, prize))
        except Exception:
            cursor.execute("INSERT INTO tournaments (Tournament_Name, Game_Title, Start_Date, Prize_Pool) VALUES (?, ?, ?, ?);", (name, game, sdate, prize))

    players_data = [
        ('TenZ', 1, 'Duelist', 23, 1250000.00),
        ('zekken', 1, 'Duelist', 20, 450000.00),
        ('Derke', 2, 'Duelist', 21, 850000.00),
        ('Boaster', 2, 'Controller', 28, 620000.00),
        ('something', 3, 'Duelist', 22, 510000.00),
        ('f0rsakeN', 3, 'Flex', 20, 580000.00),
        ('leaf', 4, 'Duelist', 21, 390000.00),
        ('Jamppi', 5, 'Initiator', 22, 420000.00)
    ]
    for pname, tid, role, age, earn in players_data:
        try:
            cursor.execute("INSERT INTO players (Player_Name, Team_ID, Role, Age, Total_Earnings) VALUES (%s, %s, %s, %s, %s);", (pname, tid, role, age, earn))
        except Exception:
            cursor.execute("INSERT INTO players (Player_Name, Team_ID, Role, Age, Total_Earnings) VALUES (?, ?, ?, ?, ?);", (pname, tid, role, age, earn))

    perf_data = [
        (1, 1, 24, 12, 6, 3850, 42.5, 'Win'),
        (1, 2, 20, 14, 5, 3200, 38.0, 'Win'),
        (2, 3, 25, 11, 5, 3950, 45.2, 'Win'),
        (2, 4, 12, 15, 14, 2100, 22.0, 'Loss'),
        (3, 5, 28, 13, 6, 4500, 48.0, 'Win'),
        (3, 6, 22, 14, 12, 3500, 35.5, 'Win'),
        (4, 1, 32, 16, 8, 5200, 51.0, 'Win'),
        (4, 3, 27, 18, 7, 4300, 44.0, 'Loss'),
        (5, 7, 26, 13, 5, 4100, 39.5, 'Win'),
        (6, 8, 18, 15, 9, 2900, 31.0, 'Loss')
    ]
    for tourney_id, pid, k, d, a, dmg, hs, res in perf_data:
        try:
            cursor.execute("INSERT INTO match_performance (Tournament_ID, Player_ID, Kills, Deaths, Assists, Damage_Dealt, Headshot_Percentage, Match_Result) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);",
                           (tourney_id, pid, k, d, a, dmg, hs, res))
        except Exception:
            cursor.execute("INSERT INTO match_performance (Tournament_ID, Player_ID, Kills, Deaths, Assists, Damage_Dealt, Headshot_Percentage, Match_Result) VALUES (?, ?, ?, ?, ?, ?, ?, ?);",
                           (tourney_id, pid, k, d, a, dmg, hs, res))

    conn.commit()

# -----------------------------------------------------------------------------
# SIDEBAR CONFIGURATION
# -----------------------------------------------------------------------------
st.sidebar.title("🎮 E-sports Dashboard")
st.sidebar.markdown("---")

st.sidebar.subheader("🔌 MySQL Credentials")
db_host = st.sidebar.text_input("MySQL Host", value="localhost")
db_port = st.sidebar.text_input("MySQL Port", value="3306")
db_user = st.sidebar.text_input("MySQL User", value="root")
db_pass = st.sidebar.text_input("MySQL Password", value="Kk@23145", type="password")
db_name = st.sidebar.text_input("Database Name", value="esports_db")

conn, engine_type = get_mysql_connection(db_host, db_user, db_pass, db_name, db_port)
if conn is None:
    st.sidebar.warning("⚠️ Local MySQL Server offline. Running Embedded SQLite Engine...")
    conn, engine_type = get_sqlite_fallback()

initialize_database(conn, engine_type)

st.sidebar.success(f"Connected: **{engine_type}**")
st.sidebar.markdown("---")

# Main Dashboard Title
st.title("🏆 E-sports Tournament Management & Performance Analytics System")
st.markdown("Production-Ready Python Application integrated with MySQL Relational Database.")

# -----------------------------------------------------------------------------
# EXACT 4 REQUIRED CORE FUNCTIONAL MODULE TABS
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🏛️ Tab 1: Tournament Management Hub",
    "📝 Tab 2: Match & Performance Data Entry",
    "📊 Tab 3: Player & Team Analytics",
    "📈 Tab 4: Visualizations & Insights"
])

# =============================================================================
# TAB 1: TOURNAMENT MANAGEMENT HUB
# =============================================================================
with tab1:
    st.header("Tournament & Franchise Registration Hub")
    st.markdown("Register new Tournaments, Teams, and Players directly into MySQL database tables.")

    col1, col2, col3 = st.columns(3)

    # Form 1: Register Team
    with col1:
        st.subheader("➕ Add New Team")
        with st.form("add_team_form", clear_on_submit=True):
            t_name = st.text_input("Team Name (e.g. Sentinels)")
            t_region = st.selectbox("Region", ["NA", "EU", "APAC", "LATAM", "KR", "CN"])
            t_coach = st.text_input("Head Coach Name")
            submit_team = st.form_submit_button("Register Team")

            if submit_team and t_name and t_coach:
                cursor = conn.cursor()
                try:
                    cursor.execute("INSERT INTO teams (Team_Name, Region, Coach) VALUES (%s, %s, %s);", (t_name, t_region, t_coach))
                except Exception:
                    cursor.execute("INSERT INTO teams (Team_Name, Region, Coach) VALUES (?, ?, ?);", (t_name, t_region, t_coach))
                conn.commit()
                st.toast(f"✅ Team '{t_name}' registered in MySQL!", icon="🎉")
                st.rerun()

    # Form 2: Register Player
    with col2:
        st.subheader("👤 Add New Player")
        teams_df = pd.read_sql_query("SELECT Team_ID, Team_Name FROM teams;", conn)
        team_map = dict(zip(teams_df['Team_Name'], teams_df['Team_ID'])) if not teams_df.empty else {}

        with st.form("add_player_form", clear_on_submit=True):
            p_name = st.text_input("Player Name (e.g. TenZ)")
            p_team = st.selectbox("Select Team", list(team_map.keys()) if team_map else ["No Teams Registered"])
            p_role = st.selectbox("Role", ["Duelist", "Initiator", "Controller", "Sentinel", "Flex", "Sniper"])
            p_age = st.number_input("Age", min_value=16, max_value=40, value=21)
            p_earn = st.number_input("Career Earnings ($)", min_value=0.0, value=50000.0)
            submit_player = st.form_submit_button("Register Player")

            if submit_player and p_name and p_team in team_map:
                cursor = conn.cursor()
                tid = team_map[p_team]
                try:
                    cursor.execute("INSERT INTO players (Player_Name, Team_ID, Role, Age, Total_Earnings) VALUES (%s, %s, %s, %s, %s);",
                                   (p_name, tid, p_role, p_age, p_earn))
                except Exception:
                    cursor.execute("INSERT INTO players (Player_Name, Team_ID, Role, Age, Total_Earnings) VALUES (?, ?, ?, ?, ?);",
                                   (p_name, tid, p_role, p_age, p_earn))
                conn.commit()
                st.toast(f"✅ Player '{p_name}' assigned to {p_team}!", icon="🎉")
                st.rerun()

    # Form 3: Register Tournament
    with col3:
        st.subheader("🏆 Add New Tournament")
        with st.form("add_tourney_form", clear_on_submit=True):
            tr_name = st.text_input("Tournament Name")
            tr_game = st.selectbox("Game Title", ["Valorant", "BGMI", "CS2", "Dota 2", "League of Legends"])
            tr_date = st.date_input("Start Date")
            tr_prize = st.number_input("Prize Pool ($ USD)", min_value=1000.0, value=250000.0)
            submit_tr = st.form_submit_button("Create Tournament")

            if submit_tr and tr_name:
                cursor = conn.cursor()
                try:
                    cursor.execute("INSERT INTO tournaments (Tournament_Name, Game_Title, Start_Date, Prize_Pool) VALUES (%s, %s, %s, %s);",
                                   (tr_name, tr_game, str(tr_date), tr_prize))
                except Exception:
                    cursor.execute("INSERT INTO tournaments (Tournament_Name, Game_Title, Start_Date, Prize_Pool) VALUES (?, ?, ?, ?);",
                                   (tr_name, tr_game, str(tr_date), tr_prize))
                conn.commit()
                st.toast(f"✅ Tournament '{tr_name}' created!", icon="🎉")
                st.rerun()

    st.markdown("---")
    st.subheader("📋 Active Tournaments & Schedule Inspector")

    tourneys_df = pd.read_sql_query("SELECT * FROM tournaments;", conn)
    if not tourneys_df.empty:
        games = ["All Games"] + list(tourneys_df['Game_Title'].unique())
        sel_game = st.selectbox("Filter Tournaments by Game Title:", games)

        filtered_tourneys = tourneys_df if sel_game == "All Games" else tourneys_df[tourneys_df['Game_Title'] == sel_game]
        st.dataframe(filtered_tourneys, use_container_width=True)
    else:
        st.info("No tournaments registered in MySQL database yet.")

# =============================================================================
# TAB 2: MATCH & PERFORMANCE DATA ENTRY
# =============================================================================
with tab2:
    st.header("Match & Performance Data Entry Logger")
    st.markdown("Log individual match results and player statistics linked to specific tournaments.")

    tourneys_df = pd.read_sql_query("SELECT Tournament_ID, Tournament_Name FROM tournaments;", conn)
    players_df = pd.read_sql_query("SELECT Player_ID, Player_Name FROM players;", conn)

    tourney_map = dict(zip(tourneys_df['Tournament_Name'], tourneys_df['Tournament_ID'])) if not tourneys_df.empty else {}
    player_map = dict(zip(players_df['Player_Name'], players_df['Player_ID'])) if not players_df.empty else {}

    if tourney_map and player_map:
        with st.form("match_entry_form", clear_on_submit=True):
            st.subheader("➕ Log Match Performance")
            c1, c2, c3 = st.columns(3)
            with c1:
                sel_tr = st.selectbox("Select Tournament", list(tourney_map.keys()))
                sel_pl = st.selectbox("Select Player", list(player_map.keys()))
                match_res = st.selectbox("Match Result", ["Win", "Loss", "Draw"])
            with c2:
                kills = st.number_input("Kills", min_value=0, value=20)
                deaths = st.number_input("Deaths", min_value=0, value=12)
                assists = st.number_input("Assists", min_value=0, value=5)
            with c3:
                damage = st.number_input("Damage Dealt (HP)", min_value=0, value=3500)
                headshot = st.number_input("Headshot %", min_value=0.0, max_value=100.0, value=40.0)

            submit_match = st.form_submit_button("Log Match Statistics")

            if submit_match:
                tr_id = tourney_map[sel_tr]
                pl_id = player_map[sel_pl]
                cursor = conn.cursor()
                try:
                    cursor.execute("""
                        INSERT INTO match_performance (Tournament_ID, Player_ID, Kills, Deaths, Assists, Damage_Dealt, Headshot_Percentage, Match_Result)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
                    """, (tr_id, pl_id, kills, deaths, assists, damage, headshot, match_res))
                except Exception:
                    cursor.execute("""
                        INSERT INTO match_performance (Tournament_ID, Player_ID, Kills, Deaths, Assists, Damage_Dealt, Headshot_Percentage, Match_Result)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?);
                    """, (tr_id, pl_id, kills, deaths, assists, damage, headshot, match_res))
                conn.commit()
                st.toast(f"✅ Match stats logged for {sel_pl}!", icon="🎯")
                st.rerun()
    else:
        st.warning("Please register at least one Tournament and Player in Tab 1 before logging match stats.")

    st.markdown("---")
    st.subheader("📜 Recent Match Performance Logs")

    recent_logs = pd.read_sql_query("""
        SELECT 
            m.Match_ID, t.Tournament_Name, p.Player_Name, 
            m.Kills, m.Deaths, m.Assists, m.Damage_Dealt, m.Headshot_Percentage, m.Match_Result
        FROM match_performance m
        JOIN tournaments t ON m.Tournament_ID = t.Tournament_ID
        JOIN players p ON m.Player_ID = p.Player_ID
        ORDER BY m.Match_ID DESC;
    """, conn)
    st.dataframe(recent_logs, use_container_width=True)

# =============================================================================
# TAB 3: PLAYER & TEAM ANALYTICS
# =============================================================================
with tab3:
    st.header("Advanced Player & Team Analytics (SQL Powered)")
    st.markdown("Executes SQL aggregation queries via Pandas to calculate core KPIs and metrics.")

    # Core Metrics Cards
    kpi_query = """
        SELECT 
            (SELECT SUM(Prize_Pool) FROM tournaments) as Total_Prize,
            (SELECT p.Player_Name FROM match_performance m JOIN players p ON m.Player_ID = p.Player_ID GROUP BY p.Player_Name ORDER BY SUM(m.Kills) DESC LIMIT 1) as Top_Fragger,
            (SELECT p.Player_Name FROM match_performance m JOIN players p ON m.Player_ID = p.Player_ID GROUP BY p.Player_Name ORDER BY (SUM(m.Kills)/NULLIF(SUM(m.Deaths),0)) DESC LIMIT 1) as High_KD_Player,
            (SELECT p.Player_Name FROM match_performance m JOIN players p ON m.Player_ID = p.Player_ID WHERE m.Match_Result = 'Win' GROUP BY p.Player_Name ORDER BY COUNT(*) DESC LIMIT 1) as MVP_Player
    """
    try:
        kpi_df = pd.read_sql_query(kpi_query, conn)
        tot_prize = kpi_df.iloc[0]['Total_Prize'] or 0.0
        top_frag = kpi_df.iloc[0]['Top_Fragger'] or "N/A"
        high_kd = kpi_df.iloc[0]['High_KD_Player'] or "N/A"
        mvp = kpi_df.iloc[0]['MVP_Player'] or "N/A"
    except Exception:
        tot_prize, top_frag, high_kd, mvp = 0.0, "N/A", "N/A", "N/A"

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💰 Total Prize Money Won", f"${tot_prize:,.2f}")
    m2.metric("🎯 Top Fragger", top_frag)
    m3.metric("⚡ Highest K/D Ratio", high_kd)
    m4.metric("👑 Most Valuable Player (MVP)", mvp)

    st.markdown("---")

    # Interactive Player & Team Selection Filters
    players_list_df = pd.read_sql_query("SELECT Player_Name FROM players;", conn)
    teams_list_df = pd.read_sql_query("SELECT Team_Name FROM teams;", conn)

    cf1, cf2 = st.columns(2)
    with cf1:
        sel_pl_filter = st.selectbox("Select Player to Filter Performance:", ["All Players"] + list(players_list_df['Player_Name']))
    with cf2:
        sel_tm_filter = st.selectbox("Select Team to Inspect Roster:", ["All Teams"] + list(teams_list_df['Team_Name']))

    analytics_query = """
        SELECT 
            p.Player_Name,
            t.Team_Name,
            t.Region,
            p.Role,
            COUNT(m.Match_ID) as Matches_Played,
            SUM(m.Kills) as Total_Kills,
            SUM(m.Deaths) as Total_Deaths,
            SUM(m.Assists) as Total_Assists,
            ROUND(SUM(m.Kills) * 1.0 / NULLIF(SUM(m.Deaths), 0), 2) as KD_Ratio,
            ROUND(AVG(m.Damage_Dealt), 0) as Avg_Damage_Per_Match,
            ROUND(AVG(m.Headshot_Percentage), 1) as Avg_Headshot_Pct
        FROM players p
        JOIN teams t ON p.Team_ID = t.Team_ID
        LEFT JOIN match_performance m ON p.Player_ID = m.Player_ID
        GROUP BY p.Player_ID, p.Player_Name, t.Team_Name, t.Region, p.Role
    """
    analytics_df = pd.read_sql_query(analytics_query, conn)

    if sel_pl_filter != "All Players":
        analytics_df = analytics_df[analytics_df['Player_Name'] == sel_pl_filter]
    if sel_tm_filter != "All Teams":
        analytics_df = analytics_df[analytics_df['Team_Name'] == sel_tm_filter]

    st.subheader("📊 Aggregated Player & Team Performance Metrics Table")
    st.dataframe(analytics_df, use_container_width=True)

    with st.expander("🔍 Inspect Underlying SQL Query"):
        st.code(analytics_query, language="sql")

# =============================================================================
# TAB 4: VISUALIZATIONS & INSIGHTS
# =============================================================================
with tab4:
    st.header("Dynamic Data Visualizations & Insights")
    st.markdown("Interactive Plotly charts evaluating combat efficiency, damage correlations, and prize pool distribution.")

    viz_query = """
        SELECT 
            p.Player_Name,
            t.Team_Name,
            t.Region,
            tr.Game_Title,
            tr.Prize_Pool,
            m.Kills,
            m.Deaths,
            m.Damage_Dealt,
            m.Match_Result
        FROM match_performance m
        JOIN players p ON m.Player_ID = p.Player_ID
        JOIN teams t ON p.Team_ID = t.Team_ID
        JOIN tournaments tr ON m.Tournament_ID = tr.Tournament_ID;
    """
    viz_df = pd.read_sql_query(viz_query, conn)

    if not viz_df.empty:
        c1, c2 = st.columns(2)

        # Bar Chart comparing top players by Total Kills and K/D Ratio
        with c1:
            st.subheader("🎯 Top Players by Total Kills and K/D Ratio")
            player_grp = viz_df.groupby('Player_Name').agg(
                Total_Kills=('Kills', 'sum'),
                Total_Deaths=('Deaths', 'sum')
            ).reset_index()
            player_grp['KD_Ratio'] = np.round(player_grp['Total_Kills'] / np.maximum(player_grp['Total_Deaths'], 1), 2)
            player_grp = player_grp.sort_values(by='Total_Kills', ascending=False)

            fig1 = px.bar(
                player_grp, x='Player_Name', y='Total_Kills',
                color='KD_Ratio', color_continuous_scale='plasma',
                title="Top Players by Total Eliminations & K/D Efficiency",
                labels={'Player_Name': 'Player Alias', 'Total_Kills': 'Total Kills'}
            )
            fig1.update_layout(template="plotly_dark", height=420)
            st.plotly_chart(fig1, use_container_width=True)

        # Scatter plot analyzing Correlation between Damage Dealt and Match Win Rate
        with c2:
            st.subheader("💥 Damage Dealt vs Match Win Rate Correlation")
            fig2 = px.scatter(
                viz_df, x='Damage_Dealt', y='Kills',
                color='Match_Result', size='Kills',
                hover_data=['Player_Name', 'Team_Name'],
                title="Correlation: Combat Damage Dealt (HP) vs Kills & Match Outcome",
                color_discrete_map={'Win': '#10b981', 'Loss': '#ef4444', 'Draw': '#f59e0b'}
            )
            fig2.update_layout(template="plotly_dark", height=420)
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")

        c3, c4 = st.columns(2)

        # Pie chart / Donut chart showing Prize Pool distribution across Game Titles
        with c3:
            st.subheader("💰 Prize Pool Share by Game Title")
            tourney_dist = pd.read_sql_query("SELECT Game_Title, SUM(Prize_Pool) as Total_Prize FROM tournaments GROUP BY Game_Title;", conn)

            fig3 = px.pie(
                tourney_dist, values='Total_Prize', names='Game_Title',
                hole=0.45, title="Prize Pool Distribution across E-sports Titles",
                color_discrete_sequence=px.colors.qualitative.Dark24
            )
            fig3.update_layout(template="plotly_dark", height=420)
            st.plotly_chart(fig3, use_container_width=True)

        # Pie chart / Donut chart showing Prize Pool distribution across Regions
        with c4:
            st.subheader("🌍 Regional Team Share Distribution")
            team_dist = pd.read_sql_query("SELECT Region, COUNT(*) as Team_Count FROM teams GROUP BY Region;", conn)

            fig4 = px.pie(
                team_dist, values='Team_Count', names='Region',
                hole=0.45, title="Pro Teams Count per Region",
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig4.update_layout(template="plotly_dark", height=420)
            st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("Log match performances in Tab 2 to render dynamic analytical charts.")

# Footer
st.markdown("---")
st.markdown("E-sports Tournament Management System And Tournament Performance & Player Analytics Platform • Built with Streamlit, MySQL & Plotly")

"""
===============================================================================
Database Connection Module (db_connection.py)
-------------------------------------------------------------------------------
Provides a reusable get_connection() function that reads environment variables
from a .env file using python-dotenv.

Connects to MySQL database server using mysql.connector. Includes fallback to 
embedded SQLite loaded with SQL schema & sample data if MySQL server is offline.
===============================================================================
"""

import os
import sqlite3
import re
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file at project root
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / '.env'
load_dotenv(dotenv_path=ENV_PATH)

def get_connection():
    """
    Establishes and returns a database connection.
    Reads host, port, user, password, and db_name from .env.
    
    Returns:
        connection object (mysql.connector.CMySQLConnection or sqlite3.Connection)
    """
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", 3306))
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    database = os.getenv("DB_NAME", "esports_analytics")

    try:
        import mysql.connector
        connection = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            connect_timeout=2
        )
        if connection.is_connected():
            print(f"[SUCCESS] Connected to MySQL database '{database}' at {host}:{port}")
            return connection

    except Exception as err:
        pass

    # Fallback to local SQLite database if MySQL daemon is not running
    print(f"[NOTICE] MySQL daemon offline or credentials unconfigured.")
    print("[FALLBACK] Initializing local SQLite database engine loaded with project SQL files...")
    return _initialize_sqlite_fallback(BASE_DIR)

def _initialize_sqlite_fallback(base_dir):
    """
    Helper function to build an in-memory/file SQLite database using
    schema.sql and sample_data.sql when MySQL daemon is unavailable.
    """
    sqlite_db_path = base_dir / "esports_analytics.sqlite"
    conn = sqlite3.connect(sqlite_db_path)
    cursor = conn.cursor()

    schema_file = base_dir / "SQL" / "schema.sql"
    data_file = base_dir / "SQL" / "sample_data.sql"

    # 1. Create Tables directly in SQLite dialect to guarantee successful schema initialization
    cursor.executescript("""
    DROP TABLE IF EXISTS player_match_stats;
    DROP TABLE IF EXISTS matches;
    DROP TABLE IF EXISTS players;
    DROP TABLE IF EXISTS teams;
    DROP TABLE IF EXISTS tournaments;

    CREATE TABLE tournaments (
        tournament_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        game_title TEXT NOT NULL,
        region TEXT NOT NULL,
        prize_pool REAL NOT NULL CHECK (prize_pool >= 0),
        start_date TEXT NOT NULL,
        end_date TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE teams (
        team_id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_name TEXT NOT NULL UNIQUE,
        tag TEXT NOT NULL UNIQUE,
        region TEXT NOT NULL,
        founded_year INTEGER NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE players (
        player_id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_id INTEGER NOT NULL,
        nickname TEXT NOT NULL UNIQUE,
        real_name TEXT NOT NULL,
        role TEXT NOT NULL,
        country TEXT NOT NULL,
        join_date TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (team_id) REFERENCES teams(team_id)
    );

    CREATE TABLE matches (
        match_id INTEGER PRIMARY KEY AUTOINCREMENT,
        tournament_id INTEGER NOT NULL,
        team1_id INTEGER NOT NULL,
        team2_id INTEGER NOT NULL,
        winner_team_id INTEGER NOT NULL,
        match_date TEXT NOT NULL,
        duration_minutes INTEGER NOT NULL CHECK (duration_minutes > 0),
        map_name TEXT NOT NULL,
        format_type TEXT NOT NULL DEFAULT 'BO3',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id),
        FOREIGN KEY (team1_id) REFERENCES teams(team_id),
        FOREIGN KEY (team2_id) REFERENCES teams(team_id),
        FOREIGN KEY (winner_team_id) REFERENCES teams(team_id)
    );

    CREATE TABLE player_match_stats (
        stat_id INTEGER PRIMARY KEY AUTOINCREMENT,
        match_id INTEGER NOT NULL,
        player_id INTEGER NOT NULL,
        kills INTEGER NOT NULL DEFAULT 0,
        deaths INTEGER NOT NULL DEFAULT 0,
        assists INTEGER NOT NULL DEFAULT 0,
        damage_dealt INTEGER NOT NULL DEFAULT 0,
        mvp_score REAL NOT NULL DEFAULT 0.00,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (match_id) REFERENCES matches(match_id),
        FOREIGN KEY (player_id) REFERENCES players(player_id)
    );
    """)

    # 2. Insert Sample Data
    if data_file.exists():
        with open(data_file, 'r', encoding='utf-8') as f:
            sql_script = f.read()
        
        # Clean MySQL specific non-SQLite statements
        clean_lines = []
        for line in sql_script.split('\n'):
            line_strip = line.strip()
            if line_strip.startswith("USE ") or \
               line_strip.startswith("SET FOREIGN_KEY_CHECKS") or \
               line_strip.startswith("TRUNCATE TABLE"):
                continue
            clean_lines.append(line)
        
        clean_script = "\n".join(clean_lines)
        cursor.executescript(clean_script)

    conn.commit()
    print(f"[SUCCESS] Local SQLite engine ready at: {sqlite_db_path.name}")
    return conn

if __name__ == "__main__":
    conn = get_connection()
    if conn:
        print("Database connection test completed successfully.")
        conn.close()

-- ============================================================================
-- E-sports Tournament Management Relational Database Schema (3NF)
-- Database Engine: MySQL 8.0+
-- Author: Antigravity Analytics Team
-- ============================================================================

DROP DATABASE IF EXISTS esports_analytics;
CREATE DATABASE esports_analytics CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE esports_analytics;

-- ----------------------------------------------------------------------------
-- 1. Tournaments Table
-- Represents competitive e-sports events across different regions & titles.
-- ----------------------------------------------------------------------------
CREATE TABLE tournaments (
    tournament_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    game_title VARCHAR(50) NOT NULL,
    region VARCHAR(20) NOT NULL,
    prize_pool DECIMAL(12, 2) NOT NULL CHECK (prize_pool >= 0),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_tourn_dates CHECK (end_date >= start_date)
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 2. Teams Table
-- Represents professional esports organizations participating in tournaments.
-- ----------------------------------------------------------------------------
CREATE TABLE teams (
    team_id INT AUTO_INCREMENT PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL UNIQUE,
    tag VARCHAR(10) NOT NULL UNIQUE,
    region VARCHAR(20) NOT NULL,
    founded_year INT NOT NULL CHECK (founded_year >= 2000 AND founded_year <= 2026),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 3. Players Table
-- Represents individual professional players contracted to teams.
-- ----------------------------------------------------------------------------
CREATE TABLE players (
    player_id INT AUTO_INCREMENT PRIMARY KEY,
    team_id INT NOT NULL,
    nickname VARCHAR(50) NOT NULL UNIQUE,
    real_name VARCHAR(100) NOT NULL,
    role VARCHAR(30) NOT NULL, -- e.g. Duelist, Controller, Initiator, Sentinel, Sniper
    country VARCHAR(50) NOT NULL,
    join_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_players_team FOREIGN KEY (team_id) REFERENCES teams(team_id) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

-- Index on Foreign Key column to optimize JOIN performance
CREATE INDEX idx_players_team ON players(team_id);

-- ----------------------------------------------------------------------------
-- 4. Matches Table
-- Transactional records of competitive matches played between two teams.
-- ----------------------------------------------------------------------------
CREATE TABLE matches (
    match_id INT AUTO_INCREMENT PRIMARY KEY,
    tournament_id INT NOT NULL,
    team1_id INT NOT NULL,
    team2_id INT NOT NULL,
    winner_team_id INT NOT NULL,
    match_date DATETIME NOT NULL,
    duration_minutes INT NOT NULL CHECK (duration_minutes > 0),
    map_name VARCHAR(50) NOT NULL,
    format_type VARCHAR(20) NOT NULL DEFAULT 'BO3', -- Best of 1, Best of 3, Best of 5
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_matches_tournament FOREIGN KEY (tournament_id) REFERENCES tournaments(tournament_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_matches_team1 FOREIGN KEY (team1_id) REFERENCES teams(team_id),
    CONSTRAINT fk_matches_team2 FOREIGN KEY (team2_id) REFERENCES teams(team_id),
    CONSTRAINT fk_matches_winner FOREIGN KEY (winner_team_id) REFERENCES teams(team_id),
    CONSTRAINT chk_different_teams CHECK (team1_id <> team2_id)
) ENGINE=InnoDB;

-- Indexes on Foreign Key columns for faster query execution
CREATE INDEX idx_matches_tourn ON matches(tournament_id);
CREATE INDEX idx_matches_t1 ON matches(team1_id);
CREATE INDEX idx_matches_t2 ON matches(team2_id);
CREATE INDEX idx_matches_winner ON matches(winner_team_id);

-- ----------------------------------------------------------------------------
-- 5. Player Match Stats Table
-- Detailed granular combat stats recorded per player per match.
-- ----------------------------------------------------------------------------
CREATE TABLE player_match_stats (
    stat_id INT AUTO_INCREMENT PRIMARY KEY,
    match_id INT NOT NULL,
    player_id INT NOT NULL,
    kills INT NOT NULL DEFAULT 0 CHECK (kills >= 0),
    deaths INT NOT NULL DEFAULT 0 CHECK (deaths >= 0),
    assists INT NOT NULL DEFAULT 0 CHECK (assists >= 0),
    damage_dealt INT NOT NULL DEFAULT 0 CHECK (damage_dealt >= 0),
    mvp_score DECIMAL(4, 2) NOT NULL DEFAULT 0.00 CHECK (mvp_score >= 0.00 AND mvp_score <= 10.00),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_stats_match FOREIGN KEY (match_id) REFERENCES matches(match_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_stats_player FOREIGN KEY (player_id) REFERENCES players(player_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT uq_match_player UNIQUE (match_id, player_id)
) ENGINE=InnoDB;

-- Foreign Key Indexes
CREATE INDEX idx_stats_match ON player_match_stats(match_id);
CREATE INDEX idx_stats_player ON player_match_stats(player_id);

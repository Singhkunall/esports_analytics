# E-sports Analytics Data Dictionary

This document details the database schema, table structures, column definitions, data types, and integrity constraints used across the E-sports Tournament Analytics system.

---

## 1. Table: `tournaments`
Stores information about professional e-sports competitions.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `tournament_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each tournament event. |
| `name` | VARCHAR(100) | NOT NULL | Official commercial title of the tournament. |
| `game_title` | VARCHAR(50) | NOT NULL | Game title played (e.g. Valorant). |
| `region` | VARCHAR(20) | NOT NULL | Geographic region (e.g. NA, EU, APAC, GLOBAL). |
| `prize_pool` | DECIMAL(12,2)| NOT NULL, CHECK (>= 0) | Total prize purse in USD. |
| `start_date` | DATE | NOT NULL | Event commencement date. |
| `end_date` | DATE | NOT NULL, CHECK (>= start_date) | Event conclusion date. |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | System timestamp when record was inserted. |

---

## 2. Table: `teams`
Stores information on registered franchise teams.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `team_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each team. |
| `team_name` | VARCHAR(100) | NOT NULL, UNIQUE | Official team brand name. |
| `tag` | VARCHAR(10) | NOT NULL, UNIQUE | Short 3-4 character team abbreviation tag. |
| `region` | VARCHAR(20) | NOT NULL | Primary competitive home region. |
| `founded_year` | INT | NOT NULL, CHECK (2000..2026) | Calendar year the organization was founded. |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp. |

---

## 3. Table: `players`
Stores individual professional esports player profiles.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `player_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each player. |
| `team_id` | INT | FOREIGN KEY (teams.team_id) | Foreign key reference to player's current team. |
| `nickname` | VARCHAR(50) | NOT NULL, UNIQUE | Official in-game alias. |
| `real_name` | VARCHAR(100) | NOT NULL | Player's full legal name. |
| `role` | VARCHAR(30) | NOT NULL | In-game role (Duelist, Initiator, Controller, Sentinel, Flex). |
| `country` | VARCHAR(50) | NOT NULL | Country of citizenship. |
| `join_date` | DATE | NOT NULL | Date player signed with team. |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp. |

---

## 4. Table: `matches`
Transactional records of competitive series between two teams.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `match_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique match identifier. |
| `tournament_id` | INT | FOREIGN KEY (tournaments) | Event in which match took place. |
| `team1_id` | INT | FOREIGN KEY (teams) | First participating team. |
| `team2_id` | INT | FOREIGN KEY (teams) | Second participating team. |
| `winner_team_id`| INT | FOREIGN KEY (teams) | Victimized/Winning team ID. |
| `match_date` | DATETIME | NOT NULL | Timestamp when match started. |
| `duration_minutes`| INT | NOT NULL, CHECK (> 0) | Duration of match in minutes. |
| `map_name` | VARCHAR(50) | NOT NULL | Map played during match. |
| `format_type` | VARCHAR(20) | DEFAULT 'BO3' | Format (Best of 1, Best of 3, Best of 5). |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp. |

---

## 5. Table: `player_match_stats`
Granular combat statistics recorded per player per match.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `stat_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique stat row ID. |
| `match_id` | INT | FOREIGN KEY (matches) | Match reference. |
| `player_id` | INT | FOREIGN KEY (players) | Player reference. |
| `kills` | INT | DEFAULT 0, CHECK (>= 0) | Total elimination kills in match. |
| `deaths` | INT | DEFAULT 0, CHECK (>= 0) | Total deaths incurred. |
| `assists` | INT | DEFAULT 0, CHECK (>= 0) | Total kill assists contributed. |
| `damage_dealt` | INT | DEFAULT 0, CHECK (>= 0) | Total combat damage dealt (HP). |
| `mvp_score` | DECIMAL(4,2)| DEFAULT 0.00, CHECK (0..10) | Rating score assigned by match engine. |
| `kda_ratio` | DECIMAL(5,2)| Engineered Column | `(kills + assists) / max(deaths, 1)` |
| `damage_per_minute`| DECIMAL(6,2)| Engineered Column | `damage_dealt / max(match_duration, 1)` |
| `performance_tier`| VARCHAR(20) | Engineered Column | S-Tier, A-Tier, B-Tier, or C-Tier. |

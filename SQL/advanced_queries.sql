-- ============================================================================
-- Advanced SQL Layer: Views, Stored Procedures, Triggers & Window Functions
-- Database Engine: MySQL 8.0+
-- ============================================================================

USE esports_analytics;

-- ----------------------------------------------------------------------------
-- 1. VIEW: Team Performance Summary (`vw_team_performance_summary`)
-- Aggregates matches played, wins, losses, win rate %, and prize money earned.
-- ----------------------------------------------------------------------------
DROP VIEW IF EXISTS vw_team_performance_summary;

CREATE VIEW vw_team_performance_summary AS
SELECT 
    t.team_id,
    t.team_name,
    t.tag,
    t.region,
    COUNT(m.match_id) AS matches_played,
    SUM(CASE WHEN m.winner_team_id = t.team_id THEN 1 ELSE 0 END) AS wins,
    COUNT(m.match_id) - SUM(CASE WHEN m.winner_team_id = t.team_id THEN 1 ELSE 0 END) AS losses,
    ROUND(
        (SUM(CASE WHEN m.winner_team_id = t.team_id THEN 1 ELSE 0 END) * 100.0) / NULLIF(COUNT(m.match_id), 0), 2
    ) AS win_rate_percentage,
    COALESCE(SUM(DISTINCT tr.prize_pool / 4), 0.00) AS estimated_prize_earnings
FROM teams t
LEFT JOIN matches m ON t.team_id = m.team1_id OR t.team_id = m.team2_id
LEFT JOIN tournaments tr ON m.tournament_id = tr.tournament_id
GROUP BY t.team_id, t.team_name, t.tag, t.region;

-- ----------------------------------------------------------------------------
-- 2. VIEW: Player Leaderboard (`vw_player_leaderboard`)
-- Calculates granular combat metrics, overall KDA ratio, and MVP count.
-- ----------------------------------------------------------------------------
DROP VIEW IF EXISTS vw_player_leaderboard;

CREATE VIEW vw_player_leaderboard AS
SELECT 
    p.player_id,
    p.nickname,
    p.real_name,
    p.role,
    t.team_name,
    COUNT(s.stat_id) AS matches_recorded,
    SUM(s.kills) AS total_kills,
    SUM(s.deaths) AS total_deaths,
    SUM(s.assists) AS total_assists,
    ROUND(
        (SUM(s.kills) + SUM(s.assists)) / NULLIF(SUM(s.deaths), 0), 2
    ) AS overall_kda_ratio,
    ROUND(AVG(s.damage_dealt), 0) AS avg_damage_per_match,
    SUM(CASE WHEN s.mvp_score >= 9.0 THEN 1 ELSE 0 END) AS mvp_performances
FROM players p
JOIN teams t ON p.team_id = t.team_id
JOIN player_match_stats s ON p.player_id = s.player_id
GROUP BY p.player_id, p.nickname, p.real_name, p.role, t.team_name;

-- ----------------------------------------------------------------------------
-- 3. STORED PROCEDURE: Get Tournament Insights (`sp_get_tournament_insights`)
-- Accepts a tournament_id parameter and outputs summary statistics.
-- ----------------------------------------------------------------------------
DELIMITER //

DROP PROCEDURE IF EXISTS sp_get_tournament_insights //

CREATE PROCEDURE sp_get_tournament_insights(IN p_tournament_id INT)
BEGIN
    -- Query 1: Tournament Header Details & Summary
    SELECT 
        tr.tournament_id,
        tr.name AS tournament_name,
        tr.region,
        tr.prize_pool,
        COUNT(m.match_id) AS total_matches_played,
        ROUND(AVG(m.duration_minutes), 1) AS avg_match_duration_mins
    FROM tournaments tr
    LEFT JOIN matches m ON tr.tournament_id = m.tournament_id
    WHERE tr.tournament_id = p_tournament_id
    GROUP BY tr.tournament_id, tr.name, tr.region, tr.prize_pool;

    -- Query 2: Matches & Winners Breakdown
    SELECT 
        m.match_id,
        m.match_date,
        t1.team_name AS team1,
        t2.team_name AS team2,
        tw.team_name AS winner_team,
        m.map_name,
        m.duration_minutes
    FROM matches m
    JOIN teams t1 ON m.team1_id = t1.team_id
    JOIN teams t2 ON m.team2_id = t2.team_id
    JOIN teams tw ON m.winner_team_id = tw.team_id
    WHERE m.tournament_id = p_tournament_id
    ORDER BY m.match_date ASC;
END //

DELIMITER ;

-- ----------------------------------------------------------------------------
-- 4. TRIGGER: Validate Match Winner (`trg_validate_match_winner`)
-- Ensures winner_team_id belongs to either team1_id or team2_id before insert.
-- ----------------------------------------------------------------------------
DELIMITER //

DROP TRIGGER IF EXISTS trg_validate_match_winner //

CREATE TRIGGER trg_validate_match_winner
BEFORE INSERT ON matches
FOR EACH ROW
BEGIN
    IF NEW.winner_team_id <> NEW.team1_id AND NEW.winner_team_id <> NEW.team2_id THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Validation Error: Winner team must be either Team 1 or Team 2';
    END IF;
END //

DELIMITER ;

-- ----------------------------------------------------------------------------
-- 5. WINDOW FUNCTIONS QUERIES
-- ----------------------------------------------------------------------------

-- Window Query 1: Rank Teams by Win Rate and Prize Pool per Region
SELECT 
    team_name,
    region,
    win_rate_percentage,
    RANK() OVER (PARTITION BY region ORDER BY win_rate_percentage DESC) AS regional_rank,
    DENSE_RANK() OVER (ORDER BY win_rate_percentage DESC) AS global_rank
FROM vw_team_performance_summary
ORDER BY global_rank ASC;

-- Window Query 2: Running Total of Monthly Tournament Prize Pools
SELECT 
    DATE_FORMAT(start_date, '%Y-%m') AS tournament_month,
    name AS tournament_name,
    prize_pool,
    SUM(prize_pool) OVER (ORDER BY start_date ASC) AS cumulative_prize_pool,
    AVG(prize_pool) OVER (ORDER BY start_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_avg_prize
FROM tournaments
ORDER BY start_date ASC;

-- Window Query 3: Month-over-Month Match Volume & Lag Trend Analysis
WITH monthly_matches AS (
    SELECT 
        DATE_FORMAT(match_date, '%Y-%m') AS match_month,
        COUNT(match_id) AS current_month_matches
    FROM matches
    GROUP BY DATE_FORMAT(match_date, '%Y-%m')
)
SELECT 
    match_month,
    current_month_matches,
    LAG(current_month_matches, 1, 0) OVER (ORDER BY match_month) AS previous_month_matches,
    current_month_matches - LAG(current_month_matches, 1, 0) OVER (ORDER BY match_month) AS match_volume_growth
FROM monthly_matches;

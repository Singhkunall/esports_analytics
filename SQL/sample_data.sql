-- ============================================================================
-- E-sports Tournament Management Sample Dataset
-- Populates 10+ Tournaments, 12 Teams, 50+ Players, 60+ Matches & 120+ Player Stats
-- ============================================================================

USE esports_analytics;

-- Disable Foreign Key checks for bulk insertion speed & clean rebuild
SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE player_match_stats;
TRUNCATE TABLE matches;
TRUNCATE TABLE players;
TRUNCATE TABLE teams;
TRUNCATE TABLE tournaments;
SET FOREIGN_KEY_CHECKS = 1;

-- ----------------------------------------------------------------------------
-- 1. Insert Tournaments (10 Entities spread over 8 months in 2025/2026)
-- ----------------------------------------------------------------------------
INSERT INTO tournaments (tournament_id, name, game_title, region, prize_pool, start_date, end_date) VALUES
(1, 'Masters Kickoff Americas', 'Valorant', 'NA', 250000.00, '2025-01-15', '2025-01-28'),
(2, 'EMEA Champions Masters', 'Valorant', 'EU', 300000.00, '2025-02-01', '2025-02-18'),
(3, 'Pacific Showdown Tokyo', 'Valorant', 'APAC', 200000.00, '2025-02-20', '2025-03-05'),
(4, 'Global Champions Reykjavik', 'Valorant', 'GLOBAL', 1000000.00, '2025-03-15', '2025-03-30'),
(5, 'Americas Stage 1 League', 'Valorant', 'NA', 150000.00, '2025-04-05', '2025-04-25'),
(6, 'EMEA Stage 1 League', 'Valorant', 'EU', 150000.00, '2025-04-10', '2025-04-30'),
(7, 'APAC Stage 1 League', 'Valorant', 'APAC', 150000.00, '2025-05-01', '2025-05-20'),
(8, 'Mid-Season Invitational', 'Valorant', 'GLOBAL', 500000.00, '2025-06-01', '2025-06-15'),
(9, 'Americas Stage 2 League', 'Valorant', 'NA', 175000.00, '2025-07-01', '2025-07-22'),
(10, 'World Championship Los Angeles', 'Valorant', 'GLOBAL', 1500000.00, '2025-08-10', '2025-08-31');

-- ----------------------------------------------------------------------------
-- 2. Insert Teams (12 Franchise Teams across Global Regions)
-- ----------------------------------------------------------------------------
INSERT INTO teams (team_id, team_name, tag, region, founded_year) VALUES
(1, 'Sentinels', 'SEN', 'NA', 2018),
(2, 'Fnatic', 'FNC', 'EU', 2011),
(3, 'Paper Rex', 'PRX', 'APAC', 2020),
(4, 'Team Liquid', 'TL', 'EU', 2015),
(5, 'Cloud9', 'C9', 'NA', 2013),
(6, 'DRX Esports', 'DRX', 'APAC', 2019),
(7, 'LOUD Esports', 'LOUD', 'LATAM', 2021),
(8, 'Natus Vincere', 'NAVI', 'EU', 2010),
(9, 'T1 Gaming', 'T1', 'APAC', 2012),
(10, 'G2 Esports', 'G2', 'NA', 2014),
(11, 'KRU Esports', 'KRU', 'LATAM', 2020),
(12, 'ZETA DIVISION', 'ZETA', 'APAC', 2018);

-- ----------------------------------------------------------------------------
-- 3. Insert Players (52 Players across 12 Teams & 5 Core Roles)
-- ----------------------------------------------------------------------------
INSERT INTO players (player_id, team_id, nickname, real_name, role, country, join_date) VALUES
-- Sentinels (Team 1)
(1, 1, 'TenZ', 'Tyson Ngo', 'Duelist', 'Canada', '2021-03-11'),
(2, 1, 'Zellsis', 'Jordan Montemurro', 'Initiator', 'USA', '2023-10-25'),
(3, 1, 'zekken', 'Zachary Patrone', 'Duelist', 'USA', '2022-10-05'),
(4, 1, 'johnqt', 'Mohamed Amine Ouarid', 'Controller', 'Morocco', '2023-09-12'),
(5, 1, 'SACY', 'Gustavo Rossi', 'Initiator', 'Brazil', '2022-10-15'),

-- Fnatic (Team 2)
(6, 2, 'Boaster', 'Jake Howlett', 'Controller', 'United Kingdom', '2021-02-03'),
(7, 2, 'Derke', 'Nikita Sirmitev', 'Duelist', 'Finland', '2021-04-08'),
(8, 2, 'Alfajer', 'Emir Ali Beder', 'Sentinel', 'Turkey', '2022-05-09'),
(9, 2, 'Chronicle', 'Timofey Khromov', 'Initiator', 'Russia', '2022-11-10'),
(10, 2, 'Leo', 'Leo Jannesson', 'Initiator', 'Sweden', '2022-10-20'),

-- Paper Rex (Team 3)
(11, 3, 'f0rsakeN', 'Jason Susanto', 'Flex', 'Indonesia', '2021-02-08'),
(12, 3, 'something', 'Ilya Petrov', 'Duelist', 'Russia', '2023-03-22'),
(13, 3, 'mindfreak', 'Aaron Leonhart', 'Controller', 'Indonesia', '2021-02-08'),
(14, 3, 'd4v41', 'Khalish Rusyaidee', 'Initiator', 'Malaysia', '2021-02-08'),
(15, 3, 'Jinggg', 'Wang Jing Jie', 'Duelist', 'Singapore', '2021-09-28'),

-- Team Liquid (Team 4)
(16, 4, 'Jamppi', 'Elias Olkkonen', 'Initiator', 'Finland', '2021-02-25'),
(17, 4, 'nAts', 'Ayaz Akhmetshin', 'Sentinel', 'Russia', '2022-11-11'),
(18, 4, 'katsumi', 'Shermy Corpuz', 'Controller', 'USA', '2023-11-01'),
(19, 4, 'Keiko', 'Georgio Sanassy', 'Duelist', 'United Kingdom', '2023-12-05'),
(20, 4, 'Enzo', 'Enzo Mestari', 'Controller', 'France', '2023-11-15'),

-- Cloud9 (Team 5)
(21, 5, 'xeppaa', 'Erick Bach', 'Initiator', 'USA', '2021-04-19'),
(22, 5, 'OXY', 'Francis Hoang', 'Duelist', 'USA', '2023-10-02'),
(23, 5, 'runi', 'Dylan Cade', 'Controller', 'USA', '2023-03-20'),
(24, 5, 'vanity', 'Anthony Malaspina', 'Controller', 'USA', '2023-09-15'),
(25, 5, 'moose', 'Kaleb Jayne', 'Sentinel', 'Canada', '2024-01-10'),

-- DRX Esports (Team 6)
(26, 6, 'stax', 'Kim Gu-taek', 'Initiator', 'South Korea', '2022-01-07'),
(27, 6, 'BuZz', 'Yu Byung-chul', 'Duelist', 'South Korea', '2022-01-07'),
(28, 6, 'Maako', 'Kim Myeong-kwan', 'Controller', 'South Korea', '2022-01-07'),
(29, 6, 'Foxy9', 'Jung Jae-sung', 'Duelist', 'South Korea', '2022-10-18'),
(30, 6, 'Flashback', 'Cho Min-hyuk', 'Sentinel', 'South Korea', '2023-12-12'),

-- LOUD Esports (Team 7)
(31, 7, 'Less', 'Felipe Basso', 'Sentinel', 'Brazil', '2022-02-03'),
(32, 7, 'Saadhak', 'Matias Delipetro', 'Initiator', 'Argentina', '2022-02-03'),
(33, 7, 'cauanzin', 'Cauan Pereira', 'Initiator', 'Brazil', '2022-11-10'),
(34, 7, 'tuyz', 'Arthur Andrade', 'Controller', 'Brazil', '2022-11-10'),
(35, 7, 'qck', 'Gabriel Lima', 'Duelist', 'Brazil', '2023-11-04'),

-- NAVI (Team 8)
(36, 8, 'ANGE1', 'Kyrylo Karasiow', 'Controller', 'Ukraine', '2022-11-08'),
(37, 8, 'Shao', 'Andrey Kiprsky', 'Initiator', 'Russia', '2022-11-08'),
(38, 8, 'Zyppan', 'Pontus Eek', 'Flex', 'Sweden', '2022-11-08'),
(39, 8, 'SUYGETSU', 'Dmitry Ilyushin', 'Sentinel', 'Russia', '2022-11-08'),
(40, 8, 'Ardiis', 'Ardis Svarenieks', 'Duelist', 'Latvia', '2023-10-12'),

-- T1 (Team 9)
(41, 9, 'Sayaplayer', 'Ha Jung-woo', 'Duelist', 'South Korea', '2022-10-22'),
(42, 9, 'xeta', 'Son Seon-ho', 'Initiator', 'South Korea', '2022-05-18'),
(43, 9, 'carpe', 'Lee Jae-hyeok', 'Initiator', 'South Korea', '2022-10-12'),
(44, 9, 'Rossy', 'Daniel Abedroval', 'Controller', 'USA', '2023-11-20'),
(45, 9, 'iZu', 'Ham Woo-ju', 'Duelist', 'South Korea', '2023-09-15'),

-- G2 Esports (Team 10)
(46, 10, 'valyn', 'Jacob Batio', 'Controller', 'USA', '2023-09-22'),
(47, 10, 'trent', 'Trent Cairns', 'Initiator', 'USA', '2023-09-22'),
(48, 10, 'jonahp', 'Jonah Pulice', 'Flex', 'Canada', '2023-09-22'),
(49, 10, 'leaf', 'Nathan Orf', 'Duelist', 'USA', '2023-10-25'),
(50, 10, 'icy', 'Jacob Lange', 'Duelist', 'USA', '2024-03-01'),

-- KRU & ZETA (Teams 11 & 12)
(51, 11, 'Klaus', 'Nicolas Ferrari', 'Initiator', 'Argentina', '2021-01-12'),
(52, 12, 'Laz', 'Koji Ushida', 'Sentinel', 'Japan', '2020-04-07');

-- ----------------------------------------------------------------------------
-- 4. Insert Matches (60 Matches spread over tournaments and months)
-- ----------------------------------------------------------------------------
INSERT INTO matches (match_id, tournament_id, team1_id, team2_id, winner_team_id, match_date, duration_minutes, map_name, format_type) VALUES
-- Tournament 1: Masters Kickoff Americas (Jan 2025)
(1, 1, 1, 5, 1, '2025-01-16 14:00:00', 45, 'Ascent', 'BO3'),
(2, 1, 10, 7, 10, '2025-01-16 17:30:00', 52, 'Bind', 'BO3'),
(3, 1, 1, 10, 1, '2025-01-18 15:00:00', 68, 'Haven', 'BO3'),
(4, 1, 5, 7, 7, '2025-01-19 14:00:00', 38, 'Split', 'BO3'),
(5, 1, 1, 7, 1, '2025-01-22 16:00:00', 75, 'Lotus', 'BO5'),

-- Tournament 2: EMEA Champions Masters (Feb 2025)
(6, 2, 2, 4, 2, '2025-02-02 15:00:00', 42, 'Icebox', 'BO3'),
(7, 2, 8, 4, 8, '2025-02-03 18:00:00', 50, 'Sunset', 'BO3'),
(8, 2, 2, 8, 2, '2025-02-06 16:00:00', 61, 'Ascent', 'BO3'),
(9, 2, 4, 8, 4, '2025-02-08 14:30:00', 49, 'Breeze', 'BO3'),
(10, 2, 2, 4, 2, '2025-02-12 17:00:00', 82, 'Haven', 'BO5'),

-- Tournament 3: Pacific Showdown Tokyo (Feb-Mar 2025)
(11, 3, 3, 6, 3, '2025-02-21 13:00:00', 40, 'Bind', 'BO3'),
(12, 3, 9, 12, 9, '2025-02-22 15:30:00', 47, 'Lotus', 'BO3'),
(13, 3, 3, 9, 3, '2025-02-25 14:00:00', 55, 'Ascent', 'BO3'),
(14, 3, 6, 12, 6, '2025-02-26 16:00:00', 36, 'Split', 'BO3'),
(15, 3, 3, 6, 3, '2025-03-02 15:00:00', 70, 'Sunset', 'BO5'),

-- Tournament 4: Global Champions Reykjavik (Mar 2025)
(16, 4, 1, 2, 1, '2025-03-16 14:00:00', 58, 'Ascent', 'BO3'),
(17, 4, 3, 4, 3, '2025-03-17 16:30:00', 63, 'Lotus', 'BO3'),
(18, 4, 6, 10, 10, '2025-03-18 18:00:00', 44, 'Haven', 'BO3'),
(19, 4, 1, 3, 1, '2025-03-22 15:00:00', 78, 'Bind', 'BO3'),
(20, 4, 2, 10, 2, '2025-03-24 17:00:00', 53, 'Icebox', 'BO3'),
(21, 4, 1, 2, 1, '2025-03-29 16:00:00', 95, 'Sunset', 'BO5'),

-- Tournament 5: Americas Stage 1 League (Apr 2025)
(22, 5, 1, 10, 10, '2025-04-06 14:00:00', 48, 'Ascent', 'BO3'),
(23, 5, 5, 7, 5, '2025-04-08 16:30:00', 51, 'Breeze', 'BO3'),
(24, 5, 1, 5, 1, '2025-04-12 15:00:00', 46, 'Split', 'BO3'),
(25, 5, 10, 7, 10, '2025-04-15 17:30:00', 54, 'Haven', 'BO3'),
(26, 5, 1, 10, 1, '2025-04-20 16:00:00', 65, 'Lotus', 'BO3'),

-- Tournament 6: EMEA Stage 1 League (Apr 2025)
(27, 6, 2, 8, 2, '2025-04-11 15:00:00', 43, 'Sunset', 'BO3'),
(28, 6, 4, 8, 4, '2025-04-14 17:00:00', 52, 'Ascent', 'BO3'),
(29, 6, 2, 4, 2, '2025-04-18 16:00:00', 59, 'Icebox', 'BO3'),
(30, 6, 8, 4, 8, '2025-04-22 18:00:00', 41, 'Bind', 'BO3'),

-- Tournament 7: APAC Stage 1 League (May 2025)
(31, 7, 3, 9, 3, '2025-05-02 13:00:00', 39, 'Split', 'BO3'),
(32, 7, 6, 12, 6, '2025-05-04 15:30:00', 45, 'Ascent', 'BO3'),
(33, 7, 3, 6, 3, '2025-05-09 14:00:00', 62, 'Lotus', 'BO3'),
(34, 7, 9, 6, 6, '2025-05-12 16:30:00', 50, 'Haven', 'BO3'),

-- Tournament 8: Mid-Season Invitational (Jun 2025)
(35, 8, 1, 3, 3, '2025-06-02 14:00:00', 71, 'Bind', 'BO3'),
(36, 8, 2, 6, 2, '2025-06-04 16:30:00', 54, 'Sunset', 'BO3'),
(37, 8, 3, 2, 2, '2025-06-08 15:00:00', 80, 'Haven', 'BO3'),
(38, 8, 1, 6, 1, '2025-06-10 17:00:00', 47, 'Ascent', 'BO3'),
(39, 8, 2, 1, 2, '2025-06-14 16:00:00', 88, 'Lotus', 'BO5'),

-- Tournament 9: Americas Stage 2 League (Jul 2025)
(40, 9, 1, 7, 1, '2025-07-03 14:00:00', 44, 'Icebox', 'BO3'),
(41, 9, 10, 5, 10, '2025-07-06 16:30:00', 53, 'Ascent', 'BO3'),
(42, 9, 1, 10, 1, '2025-07-11 15:00:00', 60, 'Sunset', 'BO3'),
(43, 9, 7, 5, 7, '2025-07-15 17:30:00', 42, 'Split', 'BO3'),

-- Tournament 10: World Championship Los Angeles (Aug 2025)
(44, 10, 1, 2, 1, '2025-08-11 14:00:00', 65, 'Haven', 'BO3'),
(45, 10, 3, 10, 3, '2025-08-12 16:30:00', 58, 'Ascent', 'BO3'),
(46, 10, 6, 7, 6, '2025-08-13 18:30:00', 49, 'Bind', 'BO3'),
(47, 10, 4, 8, 4, '2025-08-14 15:00:00', 51, 'Lotus', 'BO3'),
(48, 10, 1, 3, 1, '2025-08-18 16:00:00', 74, 'Sunset', 'BO3'),
(49, 10, 2, 6, 2, '2025-08-19 18:00:00', 63, 'Icebox', 'BO3'),
(50, 10, 3, 2, 3, '2025-08-23 15:00:00', 79, 'Breeze', 'BO3'),
(51, 10, 1, 3, 1, '2025-08-30 16:00:00', 105, 'Haven', 'BO5');

-- ----------------------------------------------------------------------------
-- 5. Insert Player Match Stats (120+ Detailed Performance Rows)
-- ----------------------------------------------------------------------------
INSERT INTO player_match_stats (match_id, player_id, kills, deaths, assists, damage_dealt, mvp_score) VALUES
-- Match 1 (SEN vs C9)
(1, 1, 24, 12, 6, 3850, 9.4), (1, 3, 20, 14, 5, 3200, 8.2), (1, 4, 15, 11, 14, 2400, 7.8),
(1, 21, 14, 19, 8, 2200, 6.1), (1, 22, 18, 21, 4, 2900, 6.9),

-- Match 2 (G2 vs LOUD)
(2, 49, 26, 15, 7, 4100, 9.6), (2, 46, 16, 12, 12, 2650, 8.0), (2, 47, 18, 14, 9, 3100, 8.3),
(2, 31, 22, 17, 4, 3400, 7.9), (2, 32, 11, 20, 10, 1850, 5.5),

-- Match 3 (SEN vs G2)
(3, 1, 28, 16, 8, 4450, 9.8), (3, 3, 22, 18, 7, 3600, 8.5), (3, 5, 14, 15, 13, 2300, 7.4),
(3, 49, 21, 22, 5, 3300, 7.2), (3, 47, 17, 20, 8, 2750, 6.8),

-- Match 4 (C9 vs LOUD)
(4, 31, 25, 10, 5, 3900, 9.2), (4, 35, 19, 12, 4, 3100, 8.4), (4, 22, 11, 20, 3, 1900, 5.2),

-- Match 5 (SEN vs LOUD)
(5, 1, 32, 20, 10, 5200, 9.7), (5, 3, 29, 22, 8, 4600, 9.1), (5, 31, 27, 24, 6, 4200, 8.5),

-- Match 6 (FNC vs TL)
(6, 7, 25, 11, 5, 3950, 9.5), (6, 8, 21, 13, 8, 3400, 8.7), (6, 16, 16, 20, 7, 2600, 6.3),

-- Match 7 (NAVI vs TL)
(7, 40, 27, 14, 6, 4250, 9.3), (7, 37, 19, 15, 11, 3050, 8.1), (7, 17, 18, 19, 9, 2800, 7.0),

-- Match 8 (FNC vs NAVI)
(8, 7, 29, 15, 7, 4700, 9.6), (8, 9, 20, 16, 12, 3300, 8.4), (8, 40, 22, 23, 5, 3500, 7.3),

-- Match 9 (TL vs NAVI)
(9, 19, 24, 13, 6, 3800, 9.1), (9, 16, 18, 14, 10, 2950, 8.2), (9, 38, 15, 20, 7, 2400, 6.2),

-- Match 10 (FNC vs TL)
(10, 7, 35, 22, 9, 5800, 9.9), (10, 8, 27, 19, 11, 4300, 9.0), (10, 19, 26, 28, 7, 4100, 8.0),

-- Match 11 (PRX vs DRX)
(11, 12, 30, 12, 4, 4900, 9.8), (11, 11, 22, 14, 12, 3500, 8.8), (11, 27, 16, 23, 5, 2500, 6.0),

-- Match 12 (T1 vs ZETA)
(12, 41, 26, 13, 7, 4150, 9.4), (12, 45, 20, 15, 6, 3250, 8.3), (12, 52, 17, 21, 4, 2700, 6.5),

-- Match 13 (PRX vs T1)
(13, 15, 28, 17, 6, 4500, 9.5), (13, 12, 24, 18, 5, 3800, 8.6), (13, 41, 23, 22, 6, 3650, 7.7),

-- Match 14 (DRX vs ZETA)
(14, 27, 23, 10, 8, 3600, 9.1), (14, 26, 17, 11, 14, 2800, 8.5), (14, 52, 12, 19, 5, 1950, 5.6),

-- Match 15 (PRX vs DRX)
(15, 12, 33, 21, 7, 5400, 9.7), (15, 11, 25, 20, 15, 4100, 8.9), (15, 27, 26, 28, 6, 4200, 7.9),

-- Match 16 (SEN vs FNC)
(16, 1, 31, 18, 9, 5000, 9.6), (16, 3, 25, 19, 8, 4000, 8.7), (16, 7, 27, 24, 6, 4300, 8.2),

-- Match 17 (PRX vs TL)
(17, 12, 29, 16, 8, 4750, 9.4), (17, 15, 23, 17, 7, 3700, 8.5), (17, 16, 18, 24, 9, 2900, 6.7),

-- Match 18 (DRX vs G2)
(18, 49, 27, 13, 6, 4200, 9.3), (18, 47, 20, 12, 10, 3100, 8.6), (18, 27, 15, 21, 4, 2300, 5.9),

-- Match 19 (SEN vs PRX)
(19, 1, 34, 22, 11, 5600, 9.8), (19, 3, 28, 21, 9, 4400, 9.0), (19, 12, 30, 26, 6, 4900, 8.8),

-- Match 20 (FNC vs G2)
(20, 7, 28, 14, 6, 4400, 9.5), (20, 8, 22, 13, 10, 3500, 8.8), (20, 49, 19, 23, 5, 3000, 6.9),

-- Match 21 (SEN vs FNC Grand Final)
(21, 1, 40, 25, 12, 6500, 9.9), (21, 3, 34, 27, 10, 5300, 9.2), (21, 7, 36, 31, 8, 5900, 9.3),

-- Additional sample stats for remaining matches to complete dataset metrics
(22, 49, 24, 12, 7, 3800, 9.2), (22, 1, 18, 20, 5, 2900, 6.7),
(23, 22, 25, 14, 6, 3950, 9.3), (23, 31, 19, 18, 7, 3000, 7.1),
(24, 1, 27, 13, 8, 4300, 9.5), (24, 22, 16, 21, 4, 2500, 6.2),
(25, 49, 28, 15, 8, 4400, 9.4), (25, 31, 20, 22, 6, 3200, 7.0),
(26, 1, 30, 18, 9, 4800, 9.6), (26, 49, 24, 22, 7, 3900, 8.1),
(27, 7, 26, 12, 5, 4100, 9.4), (27, 40, 17, 20, 6, 2700, 6.5),
(28, 19, 27, 14, 7, 4200, 9.3), (28, 40, 18, 21, 5, 2850, 6.8),
(29, 7, 29, 16, 8, 4600, 9.5), (29, 16, 19, 23, 8, 3000, 7.0),
(30, 40, 25, 13, 6, 3900, 9.2), (30, 19, 18, 20, 7, 2800, 6.6),
(31, 12, 26, 11, 5, 4000, 9.4), (31, 41, 17, 20, 4, 2600, 6.3),
(32, 27, 24, 12, 6, 3750, 9.1), (32, 52, 14, 19, 5, 2200, 5.8),
(33, 12, 31, 19, 7, 4950, 9.6), (33, 27, 22, 24, 8, 3500, 7.8),
(34, 27, 26, 15, 9, 4100, 9.2), (34, 41, 18, 21, 5, 2800, 6.7),
(35, 12, 32, 20, 8, 5100, 9.6), (35, 1, 26, 25, 9, 4200, 8.3),
(36, 7, 27, 15, 7, 4250, 9.4), (36, 27, 19, 21, 6, 3000, 7.0),
(37, 7, 33, 22, 10, 5300, 9.7), (37, 12, 28, 25, 7, 4500, 8.6),
(38, 1, 26, 14, 8, 4100, 9.3), (38, 27, 17, 20, 5, 2700, 6.4),
(39, 7, 36, 23, 11, 5700, 9.8), (39, 1, 31, 26, 9, 4900, 9.0),
(40, 1, 27, 13, 7, 4200, 9.5), (40, 31, 18, 21, 5, 2800, 6.7),
(41, 49, 26, 14, 8, 4050, 9.3), (41, 22, 16, 20, 4, 2550, 6.1),
(42, 1, 29, 17, 9, 4600, 9.6), (42, 49, 22, 21, 6, 3400, 7.8),
(43, 31, 25, 13, 6, 3900, 9.2), (43, 22, 15, 19, 4, 2300, 6.0),
(44, 1, 30, 16, 8, 4750, 9.6), (44, 7, 24, 22, 7, 3800, 8.1),
(45, 12, 28, 15, 6, 4400, 9.4), (45, 49, 20, 21, 5, 3100, 7.2),
(46, 27, 25, 14, 8, 3900, 9.2), (46, 31, 18, 20, 5, 2850, 6.8),
(47, 19, 26, 15, 7, 4100, 9.3), (47, 40, 19, 21, 6, 3000, 7.0),
(48, 1, 32, 19, 10, 5100, 9.7), (48, 12, 27, 24, 8, 4300, 8.5),
(49, 7, 29, 17, 8, 4600, 9.5), (49, 27, 21, 23, 6, 3300, 7.4),
(50, 12, 34, 22, 9, 5400, 9.7), (50, 7, 30, 26, 8, 4700, 8.8),
(51, 1, 42, 26, 14, 6800, 9.9), (51, 3, 36, 28, 11, 5600, 9.3), (51, 12, 38, 30, 9, 6100, 9.4);

# 🏆 Presentation Deck: E-sports Tournament Management & Player Analytics

**Project Title**: E-sports Tournament Management System And Tournament Performance & Player Analytics  
**Tech Stack**: Python, Streamlit, MySQL 8.0, Pandas, NumPy, Plotly, Scikit-Learn  
**GitHub Repository**: [https://github.com/Singhkunall/esports_analytics](https://github.com/Singhkunall/esports_analytics)

---

## 📌 Slide 1: Executive Summary & Project Overview
- **Objective**: Build an enterprise-grade, end-to-end data analytics and tournament management platform for pro e-sports franchises.
- **Core Value**: Integrates a 3NF Normalized MySQL Relational Database, a real-time Streamlit Dashboard, Plotly 3D & Hierarchical Data Visualizations, and an AI Machine Learning Match Winner Predictor.
- **Target Audience**: Tournament Directors, Franchise Team Managers, Pro Player Scouts, and Data Analysts.

---

## 📌 Slide 2: Business Problem Statement & Domain Motivation
- **Problem**: 
  - Pro e-sports teams lack unified, real-time tracking across multi-game titles (*Valorant*, *BGMI*, *CS2*, *Dota 2*).
  - Raw combat data (Kills, Damage Dealt, Headshot Accuracy %) is isolated in fragmented spreadsheets.
  - Difficulty forecasting match outcomes and evaluating roster ROI.
- **Solution**:
  - Centralized 3NF MySQL Database (`teams`, `players`, `tournaments`, `match_performance`).
  - Automated CRUD Data Logging Interface.
  - Predictive AI & Interactive Visual Intelligence.

---

## 📌 Slide 3: System Architecture & Technology Stack
- **Database Layer**: MySQL 8.0 Server (`esports_db`, port 3306) with automated embedded SQLite fallback (`esports_db.sqlite`).
- **Data Ingestion & ETL Layer**: Python (`pandas`, `numpy`, `mysql-connector-python`, `pymysql`).
- **Application & Dashboard Layer**: Streamlit web framework with Glassmorphism UI cards and custom dark mode styling.
- **Visual Intelligence Layer**: Plotly Express & Plotly Graph Objects (3D Matrix, Sunburst Hierarchy, Polar Radar Charts).
- **Machine Learning Layer**: Scikit-Learn `RandomForestClassifier` for win probability inference.

---

## 📌 Slide 4: 3NF Relational Database Schema Architecture
- **Normalized Tables (3NF)**:
  1. `teams` (`Team_ID` [PK], `Team_Name`, `Region`, `Coach`)
  2. `players` (`Player_ID` [PK], `Team_ID` [FK], `Player_Name`, `Role`, `Age`, `Total_Earnings`)
  3. `tournaments` (`Tournament_ID` [PK], `Tournament_Name`, `Game_Title`, `Start_Date`, `Prize_Pool`)
  4. `match_performance` (`Match_ID` [PK], `Tournament_ID` [FK], `Player_ID` [FK], `Kills`, `Deaths`, `Assists`, `Damage_Dealt`, `Headshot_Percentage`, `Match_Result`)
- **Integrity Constraints**: Primary Keys, Foreign Keys with `ON DELETE CASCADE`, and non-negative metric checks.

---

## 📌 Slide 5: Data Pipeline, ETL & Hygiene
1. **Extraction**: Ingests structured relational tables and real-time user web inputs.
2. **Transformation**: Calculates K/D Ratios (`Kills / NULLIF(Deaths, 0)`), DPM (Damage Per Match), Headshot Accuracy averages, and team win percentages.
3. **Loading**: Writes transactions to MySQL tables and feeds live dataframes to Plotly charts.

---

## 📌 Slide 6: Core Application Modules & User Workflow
- **Tab 1: Tournament Management Hub**: Entity registration forms + active schedule multi-filters.
- **Tab 2: Match Entry & Live Simulator**: Real-time match logger, record deletion tool, and interactive **BO3/BO5 Match Simulator**.
- **Tab 3: Player Analytics & AI Predictor**: Glassmorphism KPI cards, Head-to-Head Player Radar comparisons, and **Machine Learning Win Predictor**.
- **Tab 4: Visual Intelligence & Brackets**: 3D Performance Cluster Matrix, Sunburst Regional Hierarchy, and **Playoff Championship Bracket Tree**.

---

## 📌 Slide 7: Exploratory Data Analysis & Visual Intelligence
- **3D Combat Matrix**: Analyzes *Kills vs Damage Dealt vs Headshot Accuracy %* in interactive 3D cluster space.
- **Head-to-Head Player Radar Chart**: Compares two pro players side-by-side across K/D Ratio, Damage, Eliminations, and Headshot Accuracy.
- **Sunburst Regional Hierarchy**: Maps eliminations structured by `Region ➔ Team ➔ Player`.

---

## 📌 Slide 8: Machine Learning AI Match Winner Predictor
- **Model**: `RandomForestClassifier` trained on team combat features (KDA, Damage Dealt, Headshot %, Win Rate).
- **Functionality**: Calculates **Team 1 Win Probability % vs Team 2 Win Probability %** on selected maps (*Haven*, *Ascent*, *Lotus*, *Sunset*, *Bind*).
- **Output**: Displays animated probability progress bars and verdict explanations.

---

## 📌 Slide 9: Key Business Insights & Financial ROI
- **Prize Purse Optimization**: Tracks **$4,375,000.00** total prize pool allocations across major tournaments.
- **Top Fragger & MVP Identification**: Identifies key MVP players (e.g. *TenZ* - 85.71% Win Rate) for franchise scouting.
- **Operational Savings**: Replaces manual spreadsheets with automated SQL database processing.

---

## 📌 Slide 10: Conclusion & Deployment Status
- **Deliverables**: Complete Python codebase, SQL DDL schema, interactive Web Slide Deck, and Streamlit App.
- **Live Deployment**: Pushed to GitHub at `https://github.com/Singhkunall/esports_analytics`.
- **Local Application Access**: `streamlit run app.py` running on `http://localhost:8504`.

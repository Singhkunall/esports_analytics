# 🎮 E-sports Tournament Management System & Player Analytics

A production-ready End-to-End E-sports Analytics & Management Platform built using **Python**, **Streamlit**, **MySQL**, **Pandas**, and **Plotly**.

---

## 🚀 Key Modules & Capabilities

1. **🏛️ Tab 1: Tournament Management Hub**:
   - Automated registration forms for Teams, Players, and Tournaments into 3NF MySQL relational database tables.
   - Filter active tournaments by Game Title (*Valorant*, *BGMI*, *CS2*, *Dota 2*).

2. **📝 Tab 2: Match & Performance Data Entry**:
   - Log individual match statistics (Kills, Deaths, Assists, Damage Dealt, Headshot %, Win/Loss).
   - View recent match performance logs.

3. **📊 Tab 3: Player & Team Analytics**:
   - SQL queries executed via Pandas to calculate core KPIs (**Total Prize Money Won**, **Top Fragger**, **Highest K/D Ratio**, **MVP Player**).
   - Interactive Filters for Players and Teams.
   - Expandable SQL Code Inspector (`SELECT ... FROM players JOIN teams ...`).

4. **📈 Tab 4: Visualizations & Insights**:
   - Dynamic Plotly Bar Chart: Top Players by Total Eliminations & K/D Ratio.
   - Dynamic Plotly Scatter Plot: Combat Damage Dealt vs Win Rate Correlation.
   - Dynamic Plotly Donut Charts: Prize Pool Distribution by Game Title & Region.

---

## 🛠️ Tech Stack Required

- **Frontend & App Framework**: Streamlit
- **Database Management**: MySQL 8.0 (with automated embedded SQLite fallback)
- **Data Processing & Visualization**: Pandas, NumPy, Plotly

---

## ⚡ Quick Start Guide

### 1. Clone the Repository
```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/esports_analytics.git
cd esports_analytics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit Application
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
esports_analytics/
├── app.py                  # Main Streamlit Application Script
├── SQL/
│   └── schema.sql          # 3NF MySQL Relational Database Schema
├── requirements.txt        # Required Python Dependencies
├── README.md               # Documentation
└── .gitignore              # Ignored Files
```

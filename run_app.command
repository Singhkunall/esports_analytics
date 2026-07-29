#!/bin/bash
# Double-click script to run Streamlit E-sports Analytics App on Mac
echo "========================================================"
echo " Starting E-sports Tournament Management & Analytics Hub"
echo "========================================================"

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Install Streamlit & Plotly if needed
python3 -m pip install streamlit plotly pandas numpy mysql-connector-python pymysql scikit-learn --quiet

# Launch Streamlit App
echo "Launching Streamlit in browser at http://localhost:8501 ..."
python3 -m streamlit run app.py

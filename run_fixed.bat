@echo off
echo Starting Gene Expression Clustering Dashboard (Fixed)...
call venv/Scripts/activate
streamlit run app.py --server.port 8501 --server.headless true
pause

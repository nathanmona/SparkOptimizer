@echo off
REM Launch Streamlit App for Spark Optimizer

echo Installing dependencies...
pip install -r requirements_streamlit.txt

echo.
echo Starting Streamlit app...
echo.

streamlit run streamlit_app.py

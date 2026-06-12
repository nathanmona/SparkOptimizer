@echo off
REM Script de lancement rapide Spark Optimizer avec navigateur

title Spark Optimizer - Streamlit Web App
color 0A

echo.
echo ================================================
echo   Spark Optimizer - Web Application
echo ================================================
echo.

REM Vérifier si streamlit est installé
pip show streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo Installation des dépendances...
    pip install -r requirements_streamlit.txt
)

echo.
echo Lancement de l'application...
echo.
echo ---------- IMPORTANT ----------
echo L'application démarre sur:
echo http://localhost:8501
echo.
echo Un navigateur s'ouvrira automatiquement.
echo Fermez cette fenêtre pour arrêter l'application.
echo --------------------------------
echo.

REM Lancer Streamlit en arrière-plan et ouvrir le navigateur
start http://localhost:8501
timeout /t 3

streamlit run streamlit_app.py

pause

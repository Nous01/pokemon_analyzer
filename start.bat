@echo off
chcp 65001 >nul
echo ========================================
echo   Pokemon Battle Analyzer
echo ========================================
echo.
echo Make sure dependencies are installed:
echo   pip install -r requirements.txt
echo.
echo Then open http://127.0.0.1:5000 in your browser.
echo.
python app.py
pause

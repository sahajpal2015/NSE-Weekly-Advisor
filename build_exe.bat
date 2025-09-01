@echo off
echo NSE Weekly Advisor Builder
echo ==========================
echo.

:: Install dependencies
pip install --upgrade pip
pip install streamlit yfinance pandas numpy pyinstaller

:: Get latest script (edit with your own GitHub raw URL later)
curl -L https://raw.githubusercontent.com/YourUser/NSE-Weekly-Advisor/main/nse_advisor.py -o nse_advisor.py

:: Build exe
pyinstaller --onefile nse_advisor.py

echo.
echo Build complete! Your exe is in the "dist" folder.
pause

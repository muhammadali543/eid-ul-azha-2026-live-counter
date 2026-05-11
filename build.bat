@echo off
pip install pyinstaller
pyinstaller --onefile --windowed src/main.py
pause

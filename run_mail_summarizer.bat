@echo off
REM Script to run mail summarizer with Windows Task Scheduler
REM This batch file changes to the project directory and runs the Python module

cd /d D:\python_prac\mail_summarizer

REM Activate virtual environment and run the main script
call .venv\Scripts\activate.bat
python -m src.main

REM Pause to see any error messages (optional - remove if using Task Scheduler)
REM pause

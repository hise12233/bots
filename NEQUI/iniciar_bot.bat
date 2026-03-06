@echo off
cd /d "%~dp0"
:loop
python bot.py
echo Bot detenido. Reiniciando en 5 segundos...
timeout /t 5
goto loop

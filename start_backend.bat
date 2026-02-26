@echo off
cd /d "%~dp0inventory_project"
python manage.py runserver
pause

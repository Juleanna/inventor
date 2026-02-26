@echo off
start "Django Backend" cmd /k "cd /d "%~dp0inventory_project" && python manage.py runserver"
start "Vite Frontend" cmd /k "cd /d "%~dp0inventory_system" && npm run dev"

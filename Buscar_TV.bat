@echo off
cd /d "%~dp0"
title Buscar TV Samsung
where python >nul 2>nul && (python buscar_tv.py) || (py buscar_tv.py)
echo.
pause

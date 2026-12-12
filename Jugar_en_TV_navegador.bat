@echo off
cd /d "%~dp0"
title Lumo - servidor para la TV
where python >nul 2>nul && (python servidor_tv.py) || (py servidor_tv.py)
pause

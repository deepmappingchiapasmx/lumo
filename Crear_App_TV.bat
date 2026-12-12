@echo off
rem Regenera Lumo.wgt (la app de la TV) con el index.html y los sprites actuales.
cd /d "%~dp0"
copy /y index.html TV_App\index.html >nul
if not exist TV_App\sprites mkdir TV_App\sprites
for %%f in (hero_big hero_fire musgon erizo murcielux golem items tiles) do if exist sprites\%%f.png copy /y sprites\%%f.png TV_App\sprites\ >nul
if exist TV_App\sprites\hero_small.png del TV_App\sprites\hero_small.png
if exist TV_App\sprites\bolido.png del TV_App\sprites\bolido.png
if exist Lumo.wgt del Lumo.wgt
cd TV_App
tar -a -c -f ..\Lumo.zip config.xml icon.png index.html sprites
cd ..
ren Lumo.zip Lumo.wgt
echo Listo: Lumo.wgt actualizado. Instalalo con Apps2Samsung (opcion Custom WGT).
pause

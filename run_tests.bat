@echo off
echo ROBOT TEST RUNNER
echo ================
echo.

:MENU
echo 1. Tüm testleri çalıştır
echo 2. Smoke testleri çalıştır
echo 3. Login testleri çalıştır
echo 4. Regression testleri çalıştır
echo 5. Özel tag gir
echo 6. Testleri listele
echo 7. Çıkış
echo.

set /p choice="Seçiminiz (1-7): "

if "%choice%"=="1" python RobotRunner.py
if "%choice%"=="2" python RobotRunner.py --tags smoke
if "%choice%"=="3" python RobotRunner.py --tags login
if "%choice%"=="4" python RobotRunner.py --tags regression
if "%choice%"=="5" (
    set /p tags="Tag'leri girin: "
    python RobotRunner.py --tags %tags%
)
if "%choice%"=="6" python RobotRunner.py --list
if "%choice%"=="7" exit

echo.
pause
cls
goto MENU
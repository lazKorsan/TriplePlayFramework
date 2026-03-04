@echo off
echo ====================================
echo Robot Test Runner - Tag Bazlı Çalıştırma
echo ====================================
echo.

set /p tags="Çalıştırılacak tag'leri girin (örn: smoke,login): "

echo Seçilen tag'ler: %tags%
echo Testler çalıştırılıyor...

robot --include %tags% --outputdir Results-%tags% Tests\

echo.
echo Testler tamamlandı! Raporlar Results-%tags% klasöründe.
pause
# dosyanın yolu
# PYPWRG_XXX01.robot
# C:\Users\user\PycharmProjects\mekselina\Tests\PYPWRG_XXX01.robot
# bilgiçektiği sayfalar
# C:\Users\user\PycharmProjects\mekselina\pages\NewPracticePage.py
# beginnerMethod.py
# C:\Users\user\PycharmProjects\mekselina\testSitesi4\beginnerMethod.py


*** Settings ***
Library    ../pages_Playwright/NewPracticePage.py

*** Variables ***
${BROWSER}    chrome
${mail}    lazKorsan030320260513@gmail.com
${password}    Query.2026!

*** Test Cases ***
practiceSoftWare sitesi login testi
    practicesoftware sayfasina gider    ${BROWSER}
    practicesoftware login sayfasina gider    ${BROWSER}
    pswp gecerli mail adresini girer    ${mail}
    pswp gecerli password girer    ${password}
    pswp submit butonuna tiklar    ${BROWSER}


# basePageTest.robot
# C:\Users\user\PycharmProjects\meslina\Tests\basePageTest.robot
# C:\Users\user\PycharmProjects\meslina\pages_BASE\PracticeLoginPage.py
# C:\Users\user\PycharmProjects\meslina\pages_BASE\BasePage.py


# todo robot --outputdir Results Tests\basePageTest.robot
# todo robot Tests\basePageTest.robot
# todo robot C:\Users\user\PycharmProjects\meslina\Tests\basePageTest.robot


# basePageTest.robot
# C:\Users\user\PycharmProjects\meslina\Tests\basePageTest.robot

*** Settings ***
Library    ../pages_BASE/PracticeLoginPage.py

*** Variables ***
${MAIL}      lazKorsan@gmail.com
${PASSWORD}  Query.2026

*** Test Cases ***
Giriş Testi
    [Documentation]    Practice Software uygulamasına giriş yapma testi
    [Tags]    smoke    login
    Kullanici practice software sayfasina giderrr
    Kullanici practice software login sayfasina giderrr
    Kullanici practice software sayfasina gecerli bilgilerle girerrr    ${MAIL}    ${PASSWORD}
    Kullanici tarayiciyi kapatirrr

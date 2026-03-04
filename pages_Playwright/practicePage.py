# practicePage.py
# C:\Users\user\PycharmProjects\mekselina\testSitesi4\practicePage.py
# C:\Users\user\PycharmProjects\mekselina\properties\indinManiMucurList.py
# C:\Users\user\PycharmProjects\mekselina\testSitesi4\practiceSoftWareLocates.py
# C:\Users\user\PycharmProjects\mekselina\testSitesi4\beginnerMethod.py
import sys
import os

from utils.beginnerMethod import click_by_Xpath, sendKeys_by_Xpath

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))



import time

from playwright.sync_api import Page
from robot.api.deco import keyword

from properties.indinManiMucurList import practiceSoftWareVaraibles

from practiceSoftWareLocates import practiceSoftWareLocateList


class practicePage:
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'

    # todo Kullanici practiceSoftWare sayfasina gider
    @keyword("Navigate Practice Home")
    def navigate_practice_home(page):
        page.goto("https://practicesoftwaretesting.com/")
        time.sleep(1)

    # todo Kullanici login sayfasina gider
    @keyword("Navigate to Login Page")
    def navigate_to_login_page(page : Page):
        click_by_Xpath(page, practiceSoftWareLocateList[0], "Cyan", "Magenta")
        time.sleep(1)

    # todo Kullanici mail adresini girer
    @keyword("Send Keys User Mail")
    def sendKeys_userMail(page : Page):
        sendKeys_by_Xpath(
            page,
            practiceSoftWareLocateList[1],
            practiceSoftWareVaraibles[1],
            "Cyan",
            "Magenta"
        )
        time.sleep(1)

    # todo Kullanici sifresini girer
    @keyword("Send Keys Password")
    def sendKeys_password(page : Page):
        sendKeys_by_Xpath(
            page,
            practiceSoftWareLocateList[2],
            practiceSoftWareVaraibles[1],
            "Cyan",
            "Magenta"
        )
        time.sleep(1)
    # todo Giriş butonuna tiklar
    @keyword("Click Submit Button")
    def click_submitButton(page: Page):
        click_by_Xpath(
            page,
            practiceSoftWareLocateList[3],
            "Cyan",
            "Magenta"
        )


def test_practiceTest(page):
    practicePage.navigate_practice_home(page)
    practicePage.navigate_to_login_page(page)
    practicePage.sendKeys_userMail(page)
    practicePage.sendKeys_password(page)
    practicePage.click_submitButton(page)






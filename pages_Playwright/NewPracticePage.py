# NewPracticePage.py
# C:\Users\user\PycharmProjects\meslina\pages_Playwright\NewPracticePage.py
# C:\Users\user\PycharmProjects\meslina\utilities_human


import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import time
from playwright.sync_api import Page, sync_playwright
from robot.api.deco import keyword
from utilities_human.beginnerMethod import sendKeys_by_Xpath
from utils.beginnerMethod import click_by_Xpath






class NewPracticePage:
    ROBOT_LIBRARY_SCOPE = 'TEST SUITE'

    def __init__(self):
        self.page = None
        self.playwright = None
        self.browser = None

    @keyword("practicesoftware sayfasina gider")
    def navi_practicesoftware_home(self, browser_name="chrome"):
        if self.page is None:
            self.playwright = sync_playwright().start()
            if browser_name.lower() == 'chrome':
                self.browser = self.playwright.chromium.launch(headless=False, channel="chrome")
            elif browser_name.lower() == 'firefox':
                self.browser = self.playwright.firefox.launch(headless=False)
            else:
                self.browser = self.playwright.chromium.launch(headless=False)
            self.page = self.browser.new_page()

        self.page.goto("https://practicesoftwaretesting.com/")
        time.sleep(1)

    @keyword("practicesoftware login sayfasina gider")
    def navi_practicesoftware_loginPage(self, browser_name=None):

        click_by_Xpath(
            self.page,
            "//*[@data-test='nav-sign-in']",
            "yellow",
            "red"
        )
        time.sleep(1)

    @keyword("pswp gecerli mail adresini girer")
    def sendKeys_userMail(self, mail):
        sendKeys_by_Xpath(
            self.page,
            "//input[@id='email']",
            mail,
            "Cyan",
            "Magenta"
        )
        time.sleep(1)

    @keyword("pswp gecerli password girer")
    def sendKeys_password(self, password):
        sendKeys_by_Xpath(
            self.page,
            "//input[@id='password']",
            password,
            "Cyan",
            "Magenta"
        )
        time.sleep(1)

    @keyword("pswp submit butonuna tiklar")
    def click_submitButton(self, browser_name=None):
        click_by_Xpath(
            self.page,
            "//input[@data-test='login-submit']",
            "Cyan",
            "Magenta"
        )
        time.sleep(1)

def test_ppppaasw_01(page : Page):
    # Bu fonksiyonun çalışması için NewPracticePage sınıfının bir örneğini oluşturup
    # mevcut page nesnesini ona atamamız gerekir.
    practice_page = NewPracticePage()
    practice_page.page = page
    
    practice_page.navi_practicesoftware_home()
    practice_page.navi_practicesoftware_loginPage()
    practice_page.sendKeys_userMail("lazKorsan030320260513@gmail.com")
    practice_page.sendKeys_password("Query.2026!")
    practice_page.click_submitButton()

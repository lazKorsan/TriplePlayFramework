
from selenium.webdriver.common.by import By

from pages_BASE.BasePage import BasePage


class PracticeLoginPage(BasePage):
    # Locator'ları Java stilinde (static) yukarıya topluyoruz
    SIGN_IN_NAV_BTN = (By.XPATH, '//*[@data-test="nav-sign-in"]')
    EMAIL_BOX = (By.XPATH, '//input[@id="email"]')
    PASSWORD_BOX = (By.XPATH, '//input[@id="password"]')
    LOGIN_SUBMIT_BTN = (By.XPATH, '//input[@data-test="login-submit"]')
    URL = "https://practicesoftwaretesting.com/"

    def navigate_home(self):
        self.get_url(self.URL)

    def go_to_login_page(self):
        self.click(self.SIGN_IN_NAV_BTN)

    def login(self, email, password):
        self.write(self.EMAIL_BOX, email)
        self.write(self.PASSWORD_BOX, password)
        self.click(self.LOGIN_SUBMIT_BTN)

    def close_driver(self):
        self.driver.quit()



if __name__ == "__main__":
    login_page = PracticeLoginPage()
    login_page.navigate_home()
    login_page.go_to_login_page()
    login_page.login("lazKorsan@gmail.com", "Query.2026")

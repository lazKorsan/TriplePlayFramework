from pages_BASE.PracticeLoginPage import PracticeLoginPage


def test_practice_login_tc01():
    pagelogin=PracticeLoginPage()
    pagelogin.navigate_home()
    pagelogin.go_to_login_page()
    pagelogin.login("lazKorsan@gmail.com","Query.2026")
    pagelogin.close_driver()

if __name__ == "__main__":
    test_practice_login_tc01()

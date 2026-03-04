from pages_globalDriver.DemoqaPage import DemoqaPage


def test_login_demoqa_login():
    demoqaPage=DemoqaPage()
    demoqaPage.navi_demoqa_home()
    demoqaPage.navi_demoqa_login()
    demoqaPage.demoqa_login_procudure("lazKorsan","Query.2026!")


if __name__ == "__main__":
    demoqaPage=DemoqaPage()
    demoqaPage.navi_demoqa_home()
    demoqaPage.navi_demoqa_login()
    demoqaPage.demoqa_login_procudure("lazKorsan","Query.2026!")
    demoqaPage.close_driver()
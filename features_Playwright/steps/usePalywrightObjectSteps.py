from behave import given
from pages_Playwright.NewPracticePage import NewPracticePage

@given(u'Kullanici practicesoftware ana sayfasina gider')
def step_impl(context):
    context.practice_page = NewPracticePage()
    context.practice_page.navi_practicesoftware_home()

@given(u'Kullanici paracitcesoftware login sayfasina gider')
def step_impl(context):
    context.practice_page.navi_practicesoftware_loginPage()

@given(u'Kullanici paracitcesoftware gecerli mail adresi girer')
def step_impl(context):
    context.practice_page.sendKeys_userMail("lazKorsan030320260513@gmail.com")

@given(u'Kullanici practicesoftware gecerli password girer')
def step_impl(context):
    context.practice_page.sendKeys_password("Query.2026!")

@given(u'Kullanicipracitcesoftware submit Button basar')
def step_impl(context):
    context.practice_page.click_submitButton()

@given(u'Kullanici pracitce software sayfasini kapatir')
def step_impl(context):
    context.browser.close()

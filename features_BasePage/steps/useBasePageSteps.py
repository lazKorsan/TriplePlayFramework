from behave import given
from pages_BASE.PracticeLoginPage import PracticeLoginPage

@given(u'Kullanici practice home page sayfasina gider')
def step_impl(context):
    context.pagelogin = PracticeLoginPage()
    context.pagelogin.navigate_home()

@given(u'Kullanici login sayfasina gider')
def step_impl(context):
    context.pagelogin.go_to_login_page()

@given(u'Kullanici gecerli bilgilerle giris yapar')
def step_impl(context):
    context.pagelogin.login("lazKorsan@gmail.com", "Query.2026")

@given(u'Kullanici sayfayi kapatir')
def step_impl(context):
    context.pagelogin.close_driver()

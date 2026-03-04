from behave import given
from pages_globalDriver.DemoqaPage import DemoqaPage

@given(u'Kullanici demoqa login page sayfasina gider')
def step_impl(context):
    context.demoqaPage = DemoqaPage()
    context.demoqaPage.navi_demoqa_login()

@given(u'Kullanici demoqalogin islemlerini gerceklesitiri')
def step_impl(context):
   context.demoqaPage.demoqa_login_procudure("lazKorsan", "Query.2026!")

@given(u'Kullanici demoqatarayiciyi kapatir')
def step_impl(context):
    context.demoqaPage.close_driver()

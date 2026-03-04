import pytest
from pages_BASE.PracticeLoginPage import PracticeLoginPage


class TestLogin:

    @pytest.fixture(autouse=True)
    def setup(self):
        # Sayfa objesini oluşturuyoruz
        self.login_page = PracticeLoginPage()
        yield
        # Test bittikten sonra tarayıcıyı kapatıyoruz
        self.login_page.close_driver()

    def test_successful_login(self):
        # 1. Ana sayfaya git
        self.login_page.navigate_home()

        # 2. Login sayfasına geç
        self.login_page.go_to_login_page()

        # 3. Giriş yap
        self.login_page.login("customer@practicesoftwaretesting.com", "welcome01")

        # 4. Doğrulama (Assertion)
        # (Burada girişin başarılı olduğunu kanıtlayan bir element kontrolü yapmalısın)
        # Örnek: assert "My Account" in self.login_page.driver.page_source
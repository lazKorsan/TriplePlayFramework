# 🌈 TriplePlay Test Framework

### *✨ Üç Yaklaşım, Tek Kütüphane ✨*

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Robot Framework](https://img.shields.io/badge/robot%20framework-6.0+-green.svg?style=for-the-badge&logo=robot-framework&logoColor=white)](https://robotframework.org/)
[![Playwright](https://img.shields.io/badge/playwright-1.40+-orange.svg?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev/)
[![License](https://img.shields.io/badge/license-MIT-red.svg?style=for-the-badge)](LICENSE)

---

## 🌟 **Neden TriplePlay?**

**TriplePlay Framework**, modern test otomasyonunun tüm ihtiyaçlarını karşılamak için tasarlanmış **çok paradigmalı** bir test kütüphanesidir. Tek bir çatı altında **3 farklı test yaklaşımı** sunar:

| 🎯 Yaklaşım | 🛠️ Teknoloji | 💡 Kullanım Alanı |
|:-----------:|:-------------:|:------------------|
| 🏗️ **BasePage Pattern** | Selenium WebDriver | Geleneksel web testleri |
| 🌍 **Global Driver** | Selenium WebDriver | Hızlı prototipleme |
| 🎭 **Playwright** | Microsoft Playwright | Modern web uygulamaları |

---

## 📖 **İçindekiler**
- [🚀 Özellikler](#-özellikler)
- [🏗️ Mimari Yapı](#-mimari-yapı)
- [⚡ Hızlı Başlangıç](#-hızlı-başlangıç)
- [📝 Kullanım Senaryoları](#-kullanım-senaryoları)
- [📂 Proje Yapısı](#-proje-yapısı)

---

## 🚀 **Özellikler**

### 🎪 **Üçlü Test Mimarisi**

> **Bilgi:** TriplePlay, farklı test ihtiyaçlarına göre esnek çözümler sunar.

#### 1️⃣ BasePage Pattern ile
```python
login_page = PracticeLoginPage()
login_page.navigate_home()
login_page.login("user@test.com", "pass123")
```

#### 2️⃣ Global Driver ile
```python
driver = GlobalDriver.get_driver()
driver.find_element(By.ID, "email").send_keys("user@test.com")
```

#### 3️⃣ Playwright ile
```python
page = PlaywrightPage()
page.click('[data-test="nav-sign-in"]')
```

---

## 🏗️ **Mimari Yapı**

### 🧩 **GameBuilder Pattern**

Tüm page class'larını merkezi olarak yöneten oyun kurucu sınıf:
*   ✅ BasePage objelerini oluşturur
*   ✅ Driver yönetimini sağlar
*   ✅ Ortak metodları dağıtır

```python
class GameBuilder:
    """
    Tüm page class'larını merkezi olarak yöneten oyun kurucu sınıf
    """
    @staticmethod
    def create_page(page_type, **kwargs):
        if page_type == "login":
            return PracticeLoginPage(**kwargs)
        elif page_type == "checkout":
            return CheckoutPage(**kwargs)
```

### 🔄 **Ortak Metodlar (Shared Methods)**

```python
# shared_methods.py - Tüm test tipleri için ortak metodlar
class SharedMethods:
    def click_element(self, locator):
        # BasePage, GlobalDriver ve Playwright için ortak click metodu
        pass
    
    def send_keys(self, locator, text):
        # Üç yaklaşımda da çalışan send_keys metodu
        pass
```

### 📊 **Sistem Diyagramı**

```mermaid
graph TD
    GB[GameBuilder / Oyun Kurucu] --> PF[Page Factory]
    GB --> DF[Driver Factory]
    
    PF --> BP[BasePage Pattern]
    PF --> GD[Global Driver Pattern]
    PF --> PL[Playwright Pattern]
    
    BP --> PC[Page Classes]
    GD --> DT[Direct Test Scripts]
    PL --> PO[Page Objects]
    
    PC --> SM[Ortak Metodlar]
    DT --> SM
    PO --> SM
    
    SM --> T1[Robot Framework]
    SM --> T2[Cucumber/Behave]
    SM --> T3[Pytest/Unittest]
```

*(Not: Mermaid diyagramı desteklenmiyorsa aşağıdaki ASCII diyagramına bakınız)*

```text
TRIPLEPLAY FRAMEWORK MİMARİSİ
═══════════════════════════════════════════════════════════

                    ┌─────────────────────┐
                    │   OYUN KURUCU SINIF  │
                    │    (GameBuilder)     │
                    │  - Page Factory      │
                    │  - Driver Factory    │
                    └──────────┬──────────┘
                               │
           ┌──────────────────┼──────────────────┐
           ▼                  ▼                  ▼
    ┌───────────┐     ┌─────────────┐     ┌───────────┐
    │ BASEPAGE  │     │ GLOBALDRIVER│     │PLAYWRIGHT │
    │  Pattern  │     │   Pattern   │     │  Pattern  │
    └─────┬─────┘     └──────┬──────┘     └─────┬─────┘
          │                  │                  │
    ┌─────▼─────┐      ┌─────▼─────┐      ┌────▼─────┐
    │Page Classes│      │Direct Test│      │Page Objects│
    │ - Login   │      │ - Quick   │      │ - Modern  │
    │ - Checkout│      │   Scripts │      │   Tests   │
    └─────┬─────┘      └─────┬─────┘      └─────┬─────┘
          │                  │                  │
          └──────────────────┼──────────────────┘
                             ▼
              ┌────────────────────────────┐
              │     ORTAK METODLAR         │
              │  - click_utils.py          │
              │  - sendkey_utils.py        │
              │  - wait_utils.py           │
              └────────────────────────────┘
                             ▼
        ┌─────────────────────────────────────┐
        │      TEST KATMANLARI                │
        ├─────────────────────────────────────┤
        │  📝 Robot Framework Testleri        │
        │  🥒 Cucumber/Behave Feature'ları    │
        │  🐍 Pytest/Unittest Testleri        │
        └─────────────────────────────────────┘
```

---

## ⚡ **Hızlı Başlangıç**

```bash
# 1. Repository'yi clone'la
git clone https://github.com/kullanici/tripleplay-framework.git
cd tripleplay-framework

# 2. Bağımlılıkları yükle
pip install -r requirements.txt

# 3. Playwright browser'larını yükle
playwright install
```

---

## 📝 **Kullanım Senaryoları**

### 🐍 **Python (Pytest)**
```python
# tests/test_login.py
from pages_BASE.PracticeLoginPage import PracticeLoginPage

def test_login():
    page = PracticeLoginPage()
    page.navigate_home()
    page.login("user@test.com", "pass123")
```

### 🤖 **Robot Framework**
```robot
# tests/login_test.robot
*** Settings ***
Library    pages_BASE.PracticeLoginPage.py

*** Test Cases ***
Login Test
    Kullanici practice software sayfasina giderrr
    Kullanici practice software login sayfasina giderrr
    Kullanici gecerli bilgilerle girerrr    user@test.com    pass123
```

### 🥒 **Cucumber (Gherkin)**
```gherkin
# features/login.feature
Feature: Login
  Scenario: Successful login
    Given kullanici anasayfada
    When login butonuna tiklar
    And email "user@test.com" ve password "pass123" girer
    Then basarili giris yapmali
```

---

## 📂 **Proje Yapısı**

```text
tripleplay-framework/
│
├── 📂 core/                          # 🧠 Çekirdek kütüphane
│   ├── game_builder.py              # Oyun kurucu sınıf
│   ├── shared_methods.py            # Ortak metodlar
│   └── driver_factory.py            # Driver fabrikası
│
├── 📂 pages_BASE/                    # 🏗️ BasePage pattern sayfaları
│   ├── BasePage.py
│   ├── PracticeLoginPage.py
│   └── PracticeCheckoutPage.py
│
├── 📂 pages_PLAYWRIGHT/              # 🎭 Playwright page objeleri
│   ├── playwright_base.py
│   ├── playwright_login.py
│   └── playwright_checkout.py
│
├── 📂 global_driver/                  # 🌍 Global driver yapısı
│   ├── global_driver.py
│   └── driver_utils.py
│
├── 📂 utils/                          # 🛠️ Yardımcı araçlar
│   ├── click_utils.py
│   ├── sendkey_utils.py
│   └── driver_utils.py
│
├── 📂 Tests/                          # 🧪 Tüm test dosyaları
│   ├── 📂 robot_tests/
│   │   ├── basePageTest.robot
│   │   ├── globalDriver.robot
│   │   └── playwrightPageObjects.robot
│   │
│   ├── 📂 cucumber_features/
│   │   ├── login.feature
│   │   └── steps/
│   │       └── login_steps.py
│   │
│   └── 📂 pytest_tests/
│       ├── test_login.py
│       └── test_checkout.py
│
├── 📂 Results/                        # 📊 Test raporları
│
├── requirements.txt                    # 📦 Bağımlılıklar
├── RobotRunner.py                      # 🤖 Robot test çalıştırıcı
├── cucumber_runner.py                  # 🥒 Cucumber test çalıştırıcı
└── README.md                           # 📘 Bu dosya
```

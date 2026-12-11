# Appium Mobile Test Automation Framework (Python + Pytest + POM)

End-to-end mobile UI automation framework built with **Appium 2 (UiAutomator2)**, **Python**, and **Pytest** using the **Page Object Model (POM)** design pattern.

## Key Features
- **Page Object Model Architecture (`pages/`):** Decouples screen locators and user actions (`CatalogPage`, `LoginPage`, `ProductPage`, `CartPage`, `CheckoutPage`) from test assertions.
- **Resilient Synchronization (`BasePage`):** Centralizes explicit waits (`WebDriverWait`), W3C `mobile: scrollGesture` actions, and automatic `StaleElementReferenceException` retries for React Native screen transitions.
- **Automated HTML Reporting & Failure Screenshots (`conftest.py`):** Captures Base64 screenshots on test failure and embeds them directly into self-contained `pytest-html` reports.
- **CI/CD Ready (`.github/workflows/appium_ci.yml`):** Configured for automated regression execution and artifact reporting on GitHub Actions.

## Quick Start
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
appium
pytest -v -s --html=reports/report.html --self-contained-html

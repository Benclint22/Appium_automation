import base64
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "R8YY401A62J"
    options.udid = "R8YY401A62J"
    options.app_package = "com.saucelabs.mydemoapp.rn"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.no_reset = False

    appium_driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield appium_driver
    appium_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        appium_driver = item.funcargs.get("driver")
        if appium_driver:
            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                screenshot_b64 = appium_driver.get_screenshot_as_base64()
                extras = getattr(report, "extras", [])
                extras.append(pytest_html.extras.png(screenshot_b64))
                report.extras = extras

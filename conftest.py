import os
import pytest
from pytest_html import extras
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# ---------- Command line option ----------
def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


# ---------- Report customisation ----------
def pytest_html_report_title(report):
    report.title = "Sauce Demo UI Test Report"


def pytest_configure(config):
    config.stash[metadata_key]["Project"] = "Selenium Python Framework"
    config.stash[metadata_key]["Tester"] = "Milani Kaveesha"
    config.stash[metadata_key]["Site"] = "https://www.saucedemo.com"


# ---------- Browser fixture ----------
@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com")
    yield driver
    driver.quit()


# ---------- Screenshot on failure (saved to disk and embedded in the report) ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            driver.save_screenshot(f"screenshots/{item.name}.png")
            extra.append(extras.png(driver.get_screenshot_as_base64()))

    report.extras = extra
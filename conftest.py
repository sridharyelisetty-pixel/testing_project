import pytest
from selenium import webdriver
from utility.config_reader import get_config
from utility.screenshot_utility import take_screenshot
import allure
import sqlite3


# -----------------------------
# Driver Fixture
# -----------------------------
@pytest.fixture
def driver(request):
    browser = get_config("browser", request)
    headless = get_config("headless", request)

    options = None

    if browser == "chrome":
        options = webdriver.ChromeOptions()

        if headless == "true":
            options.add_argument("--headless")

        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()

        if headless == "true":
            options.add_argument("--headless")

        driver = webdriver.Firefox(options=options)

    else:
        raise Exception("Browser not supported")

    driver.maximize_window()

    yield driver

    driver.quit()


# -----------------------------
# Screenshot on Failure
# -----------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    data = outcome.get_result()

    if data.when == "call" and data.failed:
        driver = item.funcargs.get("driver")

        if driver:
            screenshot_path = take_screenshot(driver, item.name)

            allure.attach.file(
                screenshot_path,
                name=f"{item.name} screenshot",
                attachment_type=allure.attachment_type.PNG
            )


# -----------------------------
# Custom Command Line Options
# -----------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser name"
    )

    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment"
    )

    parser.addoption(
        "--headless",
        action="store",
        default=None,
        help="Headless mode"
    )


# -----------------------------
# Database Fixture
# -----------------------------
@pytest.fixture
def create_db():

    conn = sqlite3.connect("database/test.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            email TEXT
        )
    """)
    

    cursor.execute("""
        INSERT OR REPLACE INTO users (id, email)
        VALUES (?, ?)
    """, (2, "janet.weaver@reqres.in"))

    conn.commit()

    yield conn

    conn.close()
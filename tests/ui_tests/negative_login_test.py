from pages.login_page import LoginPage
from pages.inventory_page import Inventory_page
from utility.config_reader import get_config
import pytest

@pytest.mark.negative
def test_valid_login(driver):
    driver.get(get_config("base_url"))

    login_page = LoginPage(driver,"login_test")
    inventory_page = Inventory_page(driver,"post_login_test")

    login_page.login("standard", "sauce")

    assert "inventory" not in driver.current_url
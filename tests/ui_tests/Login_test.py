from pages.login_page import LoginPage
from pages.inventory_page import Inventory_page
from utility.config_reader import get_config
import allure
import pytest

@pytest.mark.positive
@allure.feature("login test")
@allure.story("valid login")
@allure.severity("allure.severity_level.CRITICAL")
def test_valid_login(driver):
    
    with allure.step("opening web site"):
        driver.get(get_config("base_url"))
    
    

    with allure.step("assigning login object"):
        login_page = LoginPage(driver,"login_test")
    with allure.step("assigning inventory object"):
        inventory_page = Inventory_page(driver,"post_login_test")
    with allure.step("logging in with credentials"):
        login_page.login("standard_user", "secret_sauce")
    
    
    with allure.step("checking post login "):
        assert inventory_page.get_title() == "Products"
    
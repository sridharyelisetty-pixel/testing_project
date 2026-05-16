import pytest
from pages.login_page import LoginPage
from pages.inventory_page import Inventory_page
from api.api_client import APIClient
from api import endpoints
from utility.db_utils import DBUtils
from utility.config_reader import get_config
  

@pytest.mark.integration
def test_full_flow(driver,create_db):

    # UI Login
    driver.get(get_config("base_url"))
    login_page = LoginPage(driver,"integration_testing")
    inventory_page = Inventory_page(driver,"integration_testing")

    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.get_title() == "Products"

    # API Validation
    client = APIClient()
    response = client.get(endpoints.GET_SINGLE_USER)
    api_email = response.json()["data"]["email"]

    # DB Validation
    db = DBUtils()
    db_email = db.fetch_user_email(2)

    assert api_email == db_email

    db.close()
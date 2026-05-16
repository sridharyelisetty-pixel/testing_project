import pytest
import allure
from api.api_client import APIClient
from api import endpoints
from api.payloads import create_user_payload

client = APIClient()

@pytest.mark.api
@allure.feature("API Testing")
def test_get_users():

    response = client.get(endpoints.GET_USERS)

    assert response.status_code == 200
    assert "data" in response.json()


@pytest.mark.api
def test_create_user():

    payload = create_user_payload()

    response = client.post(endpoints.CREATE_USER, payload)

    assert response.status_code == 201
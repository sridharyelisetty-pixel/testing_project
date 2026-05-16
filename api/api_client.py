import requests
from utility.config_reader import get_config
from utility.logger import get_logger
from api.headers import get_headers


class APIClient:

    def __init__(self):
        self.base_url = get_config("api_url")
        self.logger = get_logger()
        self.headers = get_headers()

    def get(self, endpoint, headers=None):

        if headers is None:
            headers = self.headers

        url = f"{self.base_url}{endpoint}"

        print("GET HEADERS:", headers)

        self.logger.info(f"GET Request: {url}")

        response = requests.get(url, headers=headers)

        print("GET RESPONSE:", response.text)

        return response

    def post(self, endpoint, payload=None, headers=None):

        if headers is None:
            headers = self.headers

        url = f"{self.base_url}{endpoint}"

        print("POST HEADERS:", headers)

        self.logger.info(f"POST Request: {url} | Payload: {payload}")

        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        print("POST RESPONSE:", response.text)

        return response
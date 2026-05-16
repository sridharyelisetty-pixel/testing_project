from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class Inventory_page(BasePage):
    
    TITLE = (By.CLASS_NAME, "title")

    def get_title(self):
        return self.find(*self.TITLE).text
    
from utility.logger import get_logger

class BasePage:
    def __init__(self,driver,test_name):
        self.driver=driver
        self.logger=get_logger("test_name")
        
    def find(self,by,locator):
        return self.driver.find_element(by,locator)
    
    def click(self,by,locator):
        self.find(by,locator).click()
        self.logger.info(f"clicked : {locator}")   
        
    def type(self,by,locator,text):
        self.logger.info(f"typing {text} in {locator}")        
        self.find(by,locator).send_keys(text)
        
        
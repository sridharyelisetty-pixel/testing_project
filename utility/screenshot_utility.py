import os
from datetime import datetime as dt
from utility.logger import get_logger

logger=get_logger("screenshot")

def take_screenshot(driver,name="failure_test"):
    dir="screenshots_of_failure_tests"
    os.makedirs(dir,exist_ok=True)
    file_name=f"{name}_{dt.now().strftime('%Y%m%d_%H%M%S')}.png"
    path=os.path.join(dir,file_name)
    driver.save_screenshot(path)
    logger.info(f"screen shot of this failed test saved at {path}")
    return path
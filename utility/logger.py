import os
import logging
from datetime import datetime

def get_logger(name="test logs"):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path=os.path.join("reports","logs",f"{timestamp}")
    
    logger=logging.getLogger(name)
    
    if not logger.handlers:
        os.makedirs(path, exist_ok=True)
        logger.setLevel(logging.INFO)
        formatter=logging.Formatter( "%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        file_path=os.path.join(path,f"{name}")
        file_handler = logging.FileHandler(file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
    return logger
    
        
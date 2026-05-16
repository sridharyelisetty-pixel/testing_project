import configparser
config = configparser.ConfigParser()
config.read(r"G:\testing_project\config_files\config.ini")

def get_config(key, request=None):
    if request:
         if key == "browser" :
         
              if request.config.getoption("--browser"):
                  
                  return request.config.getoption("--browser")
              else :
                  return config["settings"][key]
                  
            
        

         if key == "headless" and request.config.getoption("--headless"):
            return request.config.getoption("--headless")
        
        
    else:
        return config["settings"][key]
    
        
    

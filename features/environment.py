import os
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

def before_scenario(context, scenario):
    options = Options()
    
    if os.getenv("HEADLESS", "1") != "0":
        options.add_argument("--headless")
    
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    
    firefox_bin = os.getenv("FIREFOX_BIN")
    if firefox_bin:
        options.binary_location = firefox_bin

    geckodriver_path = os.getenv("GECKODRIVER_PATH")
    if geckodriver_path and os.path.exists(geckodriver_path):
        service = Service(executable_path=geckodriver_path)
        context.driver = webdriver.Firefox(service=service, options=options)
    else:
        context.driver = webdriver.Firefox(options=options)

    context.driver.implicitly_wait(10)

def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
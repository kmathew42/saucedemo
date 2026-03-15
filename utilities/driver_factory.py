from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utilities.config_reader import ConfigReader

class DriverFactory:

    @staticmethod
    def get_driver():
        config = ConfigReader.get_config()
        browser = config["browser"]

        if browser == "chrome":
            options = Options()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            driver = webdriver.Chrome(options=options)
        elif browser == "firefox":
            driver = webdriver.Firefox()
        else:
            raise ValueError("Unsupported Browser")

        driver.implicitly_wait(config["implicit_wait"])
        return driver

import pytest
from utilities.driver_factory import DriverFactory
from utilities.config_reader import ConfigReader
import os

@pytest.fixture(scope="function")
def driver():
    config = ConfigReader.get_config()
    driver = DriverFactory.get_driver()
    driver.get(config["url"])
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs['driver']
        os.makedirs("reports/screenshots", exist_ok=True)
        driver.save_screenshot(f"reports/screenshots/{item.name}.png")

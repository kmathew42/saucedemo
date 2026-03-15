import yaml
import os

class ConfigReader:
    @staticmethod
    def get_config():
        path = os.path.join(os.path.dirname(__file__), "../config/config.yaml")
        with open(path, 'r') as file:
            return yaml.safe_load(file)

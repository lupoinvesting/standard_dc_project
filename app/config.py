import json
from pydantic import BaseModel
from pathlib import Path

CONFIG_PATH = Path(__file__).parent.parent / "config.json"

class GeneralValidator(BaseModel):
    # log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    version: str



class Configuration(BaseModel):
    general: GeneralValidator


# Load the JSON data from the file into a dictionary
with open(CONFIG_PATH, "r") as file:
    config_dict = json.load(file)

# Parse the dictionary into a Configuration object
config = Configuration(**config_dict)

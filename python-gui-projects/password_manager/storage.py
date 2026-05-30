import json
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parent

# JSON file path
FILE_NAME = BASE_DIR / "data.json"


# Load saved password data
def load_data():

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}


# Save password data
def save_data(data):

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
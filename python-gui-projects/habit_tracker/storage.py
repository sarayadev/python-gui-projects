import json
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parent

# JSON file path
FILE_NAME = BASE_DIR / "habits.json"


# Load habits from JSON file
def load_habits():

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


# Save habits to JSON file
def save_habits(habits):

    with open(FILE_NAME, "w") as file:
        json.dump(habits, file, indent=4)
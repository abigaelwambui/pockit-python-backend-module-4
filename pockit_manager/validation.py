import re
import json
from pathlib import Path

#Validate user input
def validate_input(input):
    if len(input) <= 0 :
        raise ValueError ("Input cannot be empty!")

def store_exists(name):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for store in data["stores"]:
        if store["name"].strip().lower() == name.strip().lower():
            return True
    return False



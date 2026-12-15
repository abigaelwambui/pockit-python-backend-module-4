#Save data to db.json

import json
from pathlib import Path

def save_store(new_object, variable):
    db_path = Path("db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    data[variable].append(new_object)



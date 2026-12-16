#Save data to db.json

import json
from pathlib import Path

def save_data(new_object, variable):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    data[variable].append(new_object)

    with open (db_path, "w") as file:
        json.dump(data, file, indent=4)

#to load data
def load_data():
    db_path = Path("data/db.json")
    
    with open (db_path, "r") as file:
        return json.load(file)

data = load_data()




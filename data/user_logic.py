#Save user to user.json

import json
from pathlib import Path

def add_user(user):
    user_path = Path("data/user.json")

    with open (user_path, "r") as file:
        data = json.load(file)

    new_user = {
        "email": user["email"],
        "password": user["password"]
    }

    data["users"].append(new_user)

    with open (user_path, "w") as file:
        json.dump(data, file, indent=4)

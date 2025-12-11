import json

def load_users(file="users.json"):
    with open(file, "r") as f:
        users = json.load(f)
    return users

def check_credentials(username, password):
    users = load_users()
    if username in users and users[username] == password:
        return True
    return False


import json
import hashlib
import os

def create_master_password():
    password = input("Create master password: ")
    
    hashed_password = hashlib.sha256(
        password.encode()
    ).hexdigest()
    
    data = {
        "password": hashed_password
    }
    
    with open("master.json", "w") as file:
        json.dump(data, file, indent=4)
        
    print("Master password created successfully!")

def login():
    try:
        with open("master.json", "r") as file:
           data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Master password file is missing or currputed!")
        return False
        
    stored_hash = data["password"]
    
    password = input("Enter master password: ")
    
    input_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()
    
    if stored_hash == input_hash:
        print("Login successful!")
        return True
    
    print("Wrong password!")
    return False

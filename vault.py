import json
import os
from encryption import encrypt_password, decrypt_password

def load_vault():
    if not os.path.exists("vault.json"):
        return []
    
    with open("vault.json", "r") as file:
        if os.path.getsize("vault.json") == 0:
            return []
        
        return json.load(file)


def save_vault(vault):
    
    with open("vault.json", "w") as file:
        json.dump(vault, file, indent=4)
        

def add_entry():
    vault = load_vault()
    
    website = input("Enter Website: ")
    if website == "":
        print("Website cannot be empty.")
        return
    username = input("Enter Username: ")
    if username == "":
        print("Username cannot be empty")
        return
    password = input("Enter password: ")
    if password == "":
        print("password cannot be empty")
        return
    
    encrypted_password = encrypt_password(password)
    
    entry = {
        "website": website,
        "username": username,
        "password": encrypted_password
    }
    
    vault.append(entry)
    
    save_vault(vault)
    print("Entry added Successfully!")
    
def search_entry():
    vault = load_vault()
    
    website = input("Enter Your website: ")
    
    found = False
    
    for entry in vault:
        if entry["website"].lower() == website.lower():
            print("Website:", entry["website"])
            print("Username:", entry["username"])
            decrypted_password = decrypt_password(
                entry["password"]
            )
            print("password:", decrypted_password)
            
            found = True
            break
        
    if not found:
        print("Enter not found")
            
def view_entries():
    pass

def delete_entry():
    vault = load_vault()
    dele_entry = input("Enter the entry that you want to delete: ")
    
    found = False
    
    for i,entry in enumerate(vault):
        if entry["website"] == dele_entry:
            print("Found: ")
            print(f"Website: {entry['website']}")
            print(f"Username: {entry['username']}")
            print(f"Password: {entry['password']}")
            found = True
            ask = input("Delete this entry? (y/n): ").lower()
            if ask == "n":
                break
            elif ask == "y":
                vault.pop(i)
                save_vault(vault)
                print("Entry deleted")
                for entry in vault:
                    print(f"Website: {entry['website']}")
                    print(f"Username: {entry['username']}")
                    print(f"Password: {entry['password']}")
                return
            else:
                print("Invalied input?")
                
    if not found:
        print("Website not found")
        
def update_password():
    vault = load_vault()
    
    website = input("Enter website: ")
    
    for entry in vault:
        if entry["website"] == website:
            
            print("Found")
            print(f"Website: {entry['website']}")
            print(f"Username: {entry['username']}")
            
            new_password = input("Enter new password: ")
            
            entry["password"] = encrypt_password(new_password)
            
            save_vault(vault)
            
            print("password updated successfully!")
            return
        
    print("Website not found.")
            
            
           
            
        
from auth import create_master_password, login
from vault import add_entry, search_entry, delete_entry, update_password
import os

if not os.path.exists("master.json"):
    create_master_password()
    
def main_menu():
    
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Entry")
        print("2. Search Entry")
        print("3. Delete Entry")
        print("4. Update password")
        print("5. Exit")
        
        choice = input("Choose: ")
        
        if choice == "1":
            add_entry()
        elif choice == "2":
            search_entry()
        elif choice == "3":
            delete_entry()
        elif choice == "4":
            update_password()
        elif choice == "5":
            break
        else:
            print("Invalid choice")
            
if login():
    main_menu()
    
    

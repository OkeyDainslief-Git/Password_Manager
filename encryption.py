from cryptography.fernet import Fernet
import json
import os

def generate_key():
    if os.path.exists("secret.key"):
        return
    
    key = Fernet.generate_key()
    
    with open("secret.key", "wb") as file:
        file.write(key)
        
    print("Encryption key generated successfully.")
    
def load_key():
    with open("secret.key", "rb") as file:
        key = file.read()
    
    return key

def encrypt_password(password):
    key = load_key()
    fernet = Fernet(key)
    
    encrypted_password = fernet.encrypt(
        password.encode()
    )
    
    return encrypted_password.decode()

def decrypt_password(encrypted_password):
    key = load_key()
    fernet = Fernet(key)
    
    decrypted_password = fernet.decrypt(
        encrypted_password.encode()
        )
    
    return decrypted_password.decode()
    
    
    

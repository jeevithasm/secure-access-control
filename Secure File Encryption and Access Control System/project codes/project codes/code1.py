from cryptography.fernet import Fernet
import os

# Generate key (run once)
def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

# Load key
def load_key():
    return open("key.key", "rb").read()

# Encrypt file
def encrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        file_data = file.read()

    encrypted_data = f.encrypt(file_data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted_data)

    print("File encrypted successfully!")

# Decrypt file
def decrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = f.decrypt(encrypted_data)

    with open("decrypted_" + filename[:-4], "wb") as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")

# Simple login system
users = {"admin": "1234"}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Login successful!")
        return True
    else:
        print("Invalid credentials")
        return False

# Main program
def main():
    if not os.path.exists("key.key"):
        generate_key()

    if login():
        choice = input("1. Encrypt\n2. Decrypt\nChoose option: ")

        if choice == "1":
            file = input("Enter file name: ")
            encrypt_file(file)

        elif choice == "2":
            file = input("Enter encrypted file: ")
            decrypt_file(file)

        else:
            print("Invalid option")

main()
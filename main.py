import json
import os
from cryptography.fernet import Fernet

print("Welcome to PassCrypt, the best CLI password manager")

KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"

def load_or_generate_key():
    """Loads the existing key or creates a new one if it doesn't exist."""
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as key_file:
            return key_file.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        return key

def load_data():
    """Loads the password database from a JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_data(data):
    """Saves the password database to a JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Initialize cipher and data
key = load_or_generate_key()
cipher = Fernet(key)

def show_menu():
    choices = {
        "1": "Add a new password",
        "2": "Retrieve a password",
        "3": "List all services",
        "4": "Delete a password",
        "5": "Exit"
    }
    print("\nOptions:")
    for key, value in choices.items():
        print(f"{key}. {value}")

def main():
    while True:
        show_menu()
        choice = input("\nSelect an option: ")

        if choice == "1":
            service = input("Enter service name: ")
            password = input("Enter password: ")
            
            # Encrypt and save
            data = load_data()
            encrypted_pw = cipher.encrypt(password.encode()).decode()
            data[service] = encrypted_pw
            save_data(data)
            print(f"Password for {service} saved successfully.")

        elif choice == "2":
            service = input("Enter service name to retrieve: ")
            data = load_data()
            if service in data:
                encrypted_pw = data[service]
                decrypted_pw = cipher.decrypt(encrypted_pw.encode()).decode()
                print(f"Password for {service}: {decrypted_pw}")
            else:
                print("Service not found.")

        elif choice == "3":
            data = load_data()
            if data:
                print("\nStored Services:")
                for s in data.keys():
                    print(f"- {s}")
            else:
                print("No services stored yet.")

        elif choice == "4":
            service = input("Enter service name to delete: ")
            data = load_data()
            if data.pop(service, None):
                save_data(data)
                print(f"Deleted {service}.")
            else:
                print("Service not found.")

        elif choice == "5":
            print("Exiting PassCrypt. Stay safe!")
            break
        else:
            print("Invalid choice, please try again.")

def allow():
    master_pass = "demo_pass"
    pass_inp = str(input("Enter master password: \n"))
    if pass_inp == master_pass:
        print("Access granted!")
        print() #newline for clean output
        print()
        main()
    else:
        print("Wrong password! Exiting...")
        exit()

if __name__ == "__main__":
    allow()

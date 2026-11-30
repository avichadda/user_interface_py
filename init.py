import auth
import getpass
import time

print("Welcome!")

print("1. Sign Up")
print("2. Sign In")

choice = input("Choose an option: ")

email = input("Email: ")
password = getpass.getpass("Password: ")

if choice == "1":
    user = auth.signup(email, password)
    print("Signup successful! Please verify your email before logging in")
    time.sleep(5)

elif choice == "2":
    user = auth.signin(email, password)
    print("Login successful!")

else:
    print("Invalid choice!")

import auth
import getpass


def signin():
    email = input("Enter your email: ").strip()
    password = getpass.getpass("Enter your password: ")

    try:
        user = auth.signin(email, password)

        if user:
            print("Login successful!")
            return True

    except Exception as e:
        print("Login failed:", e)
        return False

    return False


if __name__ == "__main__":
    signin()

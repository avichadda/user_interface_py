
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)


# SIGNUP
def signup(email, password):
    response = supabase.auth.sign_up({
        "email": email,
        "password": password
    })
    return response.user


# SIGNIN
def signin(email, password):
    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })
    return response.user


# SIGNOUT
def signout():
    supabase.auth.sign_out()


# GET USER
def get_user():
    response = supabase.auth.get_user()
    return response.user

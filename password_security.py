
import re
import bcrypt

def is_strong_password(password):
    if len(password) < 12:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?":{}|<>]", password):
        return False
    return True

def hash_password(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt)

def verify_password(password, hashed_password):
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password)

def main():
    password = "StrongPass!2025"
    if is_strong_password(password):
        hashed = hash_password(password)
        print("Password accepted and stored securely.")
        print("Login verification:", verify_password(password, hashed))
    else:
        print("Weak password detected.")

if __name__ == "__main__":
    main()

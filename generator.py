import string
import secrets
import hashlib

def generate_password(length=12, use_upper=True, use_lower=True, use_numbers=True, use_symbols=True):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if characters == "":
        return "Select at least one option"

    password = "".join(secrets.choice(characters) for _ in range(length))
    return password


def generate_deterministic_password(user_password, site_name, length=16):
    # User password + site name ko jodo (salting)
    combined = user_password + ":" + site_name.lower()

    # SHA-256 hash banao (ye hamesha deterministic hota hai)
    hash_bytes = hashlib.sha256(combined.encode()).digest()

    # Character set jisme se password banega
    characters = string.ascii_uppercase + string.ascii_lowercase + string.digits + "!@#$%^&*"

    password = ""
    for byte in hash_bytes:
        password += characters[byte % len(characters)]

    return password[:length]




if __name__ == "__main__":
    print(generate_deterministic_password("mydog123", "instagram"))
    print(generate_deterministic_password("mydog123", "instagram"))  # same aana chahiye
    print(generate_deterministic_password("mydog123", "gmail"))      # alag aana chahiye
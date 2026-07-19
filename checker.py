import re



def load_common_passwords():
    with open("database/common_passwords.txt", "r") as file:
        passwords = file.read().splitlines()
    return set(passwords)


COMMON_PASSWORDS = load_common_passwords()


def check_strength(password):
    score = 0
    feedback = []

    # Common password check (sabse pehle check karo)
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("❌ DANGER: This is one of the most common passwords. Hackers try this first!")
        return 0, "Weak", feedback


    # Length check
    if len(password) >= 12:
        score += 20
        feedback.append("✔ Length is 12+")
    elif len(password) >= 8:
        score += 10
        feedback.append("✔ Length is 8+")
    else:
        feedback.append("❌ Too short (min 8 characters)")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 20
        feedback.append("✔ Uppercase letter found")
    else:
        feedback.append("❌ No uppercase letter")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 20
        feedback.append("✔ Lowercase letter found")
    else:
        feedback.append("❌ No lowercase letter")

    # Number check
    if re.search(r"[0-9]", password):
        score += 20
        feedback.append("✔ Number found")
    else:
        feedback.append("❌ No number")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
        feedback.append("✔ Special character found")
    else:
        feedback.append("❌ No special character")

    # Strength label
    if score <= 40:
        strength = "Weak"
    elif score <= 70:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, feedback












# if __name__ == "__main__":
#     result = check_strength("Hello123")
#     print(result)
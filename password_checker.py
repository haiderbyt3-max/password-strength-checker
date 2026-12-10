
import re
import getpass
import string


def check_password_strength(password):

    score = 0
    suggestions = []

    # Password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    # Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z).")

    # Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z).")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include numbers (0-9).")

    # Special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add special characters (!, @, #, etc.).")

    # Common password check
    common_passwords = [
        "password",
        "12345678",
        "qwerty123",
        "admin123",
        "password123"
    ]

    if password.lower() in common_passwords:
        score = 0
        suggestions.append("Avoid commonly used passwords.")

    # Strength classification
    if password.lower() in common_passwords:
        strength = "Very Weak"
    elif score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score, suggestions


def main():

    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    password = getpass.getpass("Enter your password: ")

    if not password:
        print("\nError: Password cannot be empty.")
        return

    strength, score, suggestions = check_password_strength(password)

    print("\n" + "-" * 45)
    print(f"Password Strength : {strength}")
    print(f"Security Score    : {score}/6")
    print("-" * 45)

    if suggestions:
        print("\nSecurity Suggestions:")

        for suggestion in suggestions:
            print(f"[-] {suggestion}")
    else:
        print("\n[+] Great! All basic checks passed.")

    print("\nNote: This is a basic strength estimator,")
    print("not a guarantee against password attacks.")


if __name__ == "__main__":
    main()

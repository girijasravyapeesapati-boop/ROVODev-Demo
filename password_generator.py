import random
import string

def generate_password(length=12, use_symbols=True):
    """Generate a random password of given length."""
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
    ]
    password += [random.choice(characters) for _ in range(length - 3)]
    random.shuffle(password)
    return "".join(password)

if __name__ == "__main__":
    print("🔐 Password Generator")
    print("-" * 30)
    for label, length in [("Short (8)", 8), ("Medium (12)", 12), ("Strong (16)", 16)]:
        print(f"{label}: {generate_password(length)}")

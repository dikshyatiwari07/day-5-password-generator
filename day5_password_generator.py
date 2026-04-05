# day5_password_generator.py

import random
import string

print("=== Password Generator ===")

# Ask user for password length
length = int(input("Enter password length: "))

# Combine all characters
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ""
for _ in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)
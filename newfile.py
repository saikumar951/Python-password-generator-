import random
import string

print("🔐 PASSWORD GENERATOR 🔐")

length = int(input("Enter password length: "))

print("Include the following?")
upper = input("Uppercase letters (y/n): ").lower()
lower = input("Lowercase letters (y/n): ").lower()
digits = input("Numbers (y/n): ").lower()
special = input("Special characters (y/n): ").lower()

characters = ""

if upper == 'y':
    characters += string.ascii_uppercase
if lower == 'y':
    characters += string.ascii_lowercase
if digits == 'y':
    characters += string.digits
if special == 'y':
    characters += string.punctuation

if characters == "":
    print("❌ You must select at least one character type!")
else:
    password = ""
    for i in range(length):
        password += random.choice(characters)

    print("\n✅ Generated Password:", password)
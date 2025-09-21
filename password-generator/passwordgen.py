import random
import string

print("Welcome to the password generator")

# Asking for password length

while True:
    try:
        length = int(input("How long should the password be? (e.g., 8–32): "))
        if length < 4:
            print("Try a longer password for better security.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")


# Asking for what to include

include_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
include_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
include_digits = input("Include numbers? (y/n): ").lower() == 'y'
include_symbols = input("Include symbols? (y/n): ").lower() == 'y'

#  Building the character pool

characters = ""
if include_upper:
    characters += string.ascii_uppercase
if include_lower:
    characters += string.ascii_lowercase
if include_digits:
    characters += string.digits
if include_symbols:
    characters += string.punctuation


# Error handling

if not characters:
    print("You must include at least one character type")

else:
    password = ''.join(random.choice(characters) for _ in range(length))
    print("\n Your generated password is:")

    print(password)
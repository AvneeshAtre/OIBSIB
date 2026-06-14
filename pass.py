import random

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter the desired password length: "))

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "1234567890"
symbols = "!@#$%^&*()_"
all_chars = characters + numbers + symbols

choice = input(
    "\nPress 1 for number-only password\n"
    "Press 2 for character-only password\n"
    "Press 3 for number, symbol, and character password\n"
)

password = ""

for i in range(length):
    if choice == "1":
        password += random.choice(numbers)

    elif choice == "2":
        password += random.choice(characters)

    else:
        password += random.choice(all_chars)

print("\nGenerated Password:", password)
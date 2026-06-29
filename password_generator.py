import random

letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"
symbols = "!@#$%^&*"

characters = letters + numbers + symbols

password = []

length = int(input("Enter the length: "))

for i in range(length):
    character = random.choice(characters)
    password.append(character)

password = "".join(password)

print(f"Your password is: {password}")
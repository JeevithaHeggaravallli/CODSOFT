import random
import string

print(" Password Generator")

while True:
    length = int(input("Enter password length: "))

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_chars = letters + digits + symbols

    password = "".join(random.choice(all_chars) for i in range(length))

    print("Generated Password:", password)

    again = input("Generate another? (yes/no): ")
    if again.lower() != "yes":
        print("Thank you ")
        break
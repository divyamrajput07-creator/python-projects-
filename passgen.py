import random

def password_generator(length=12, uppercase=True, lowercase=True, digits=True, symbols=True):
    uppercase= "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase="abcdefghijklmnopqrstuvwxyz"
    digits="012345678910"
    symbols="!@#$%^&*()-_=+[]{};:,.<>?/"

    characters = lowercase 

    if uppercase:
        characters += uppercase
    if lowercase:
        characters += lowercase
    if digits:
        characters += digits
    if symbols:
        characters += symbols
    
    if length<1:
        raise ValueError("Password Cannot be less than 1")
    
    password=""
    for _ in range(length):
        ran_index = random.randint(0, len(characters)-1)
        password += characters[ran_index]

    return password

if __name__== "__main__":
    length = int(input("Enter Password length: "))
    password = password_generator(length)
    print("Generated Password: ", password)
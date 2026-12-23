import random
import string


def generate_password(length):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    characters = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special)
    ]

    all_characters = lowercase + uppercase + digits + special

    for i in range(length - 4):
        characters.append(random.choice(all_characters))

    random.shuffle(characters)

    password = "".join(characters)

    return password
from generator import generate_password
from validator import validate_password

length = int(input("Şifre uzunluğunu girin (en az 8): "))

if length >= 8:
    password = generate_password(length)
    print("Oluşturulan şifre:", password)

    if validate_password(password):
        print("Şifre kurallara uygundur.")
    else:
        print("Şifre kurallara uygun değildir.")
else:
    print("Şifre en az 8 karakter olmalıdır.")
char = input("Ingrese un carácter: ")


if len(char) != 1:
    print("Por favor, ingrese solo un carácter.")
else:
    ascii_value = ord(char)  

    if 65 <= ascii_value <= 90:  # A-Z en ASCII
        print("El carácter es una MAYÚSCULA.")
    elif 97 <= ascii_value <= 122:  # a-z en ASCII
        print("El carácter es una MINÚSCULA.")
    else:
        print("No es una letra.")
opcion = input("Ingrese una opción \n1. Inicio a fin \n2. Fin a inicio\n")

cadena = input("\nIngrese la cadena finalizándola con '$': ")

if opcion == "1":
    print("\nRecorriendo de inicio a fin:")
    i = 0
    while cadena[i] != "$":
        print(cadena[i], end="")
        i += 1

elif opcion == "2":
    print("\nRecorriendo de fin a inicio:")
    i = 0
    while cadena[i] != "$":
        i += 1
    i -= 1  # Retrocede al último carácter válido antes del $

    while i >= 0 and cadena[i] != "$":
        print(cadena[i], end="")
        i -= 1

print("$")  # Imprime el centinela al fina
   
#ISIS ASTRID MEMIJE PERALTA
# 22320964
# PRACTICA 6
print(" PRACTICA 6 \nISIS ASTRID MEMIJE PERALTA")



#1
nombre = input("\nIngrese tu nombre: ")
print("Usuario: ",nombre.strip())
#2

conteo_palabras=len(nombre.replace(" ",""))
print(f"Caracteres: {conteo_palabras}")

#3
while True:
    contraseña = input("Ingrese una contraseña: ")
    if (contraseña.isdigit() or contraseña.isalpha()):
        print("\nCONTRASEÑA: ", contraseña)
        break
    print("\nLa contraseña debe contener letras o números.")


#4
print("\nNombre de usuario convertido: ",nombre.upper())

#5
conteo2=len(contraseña)
print(f"\nCaracteres contraseña: {conteo2}")

#6
print("\nFormación de contraseña: ",contraseña.isdigit())



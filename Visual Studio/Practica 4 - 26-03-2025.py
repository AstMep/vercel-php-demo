#Programa 1
print ("\nPrograma1")
texto = "Python"
print(texto[0])
print(texto[-1])
print(texto[1:4])

#Programa2
print ("\nPrograma2")
texto2="Hola Mundo"
print(len(texto2))
print(texto2.strip())
print(texto2)
print(texto2.replace("Hola", "Adios "))

#Programa3
print ("\nPrograma3")
frase= "Python es divertido"
lista_palabras = frase.split()
print(lista_palabras)
nueva_frase = "-".join(lista_palabras)
print(nueva_frase)

#Programa 4
print ("\nPrograma4")
texto3 = "Aprender Python es genial" 
print("Python" in texto3)
print(texto3.find("Python"))
print(texto3.count("e"))
nombre = "Ana"
edad = 25

#Programa 5
print ("\nPrograma5")
print(f"Mi nombre es {nombre} y tengo {edad} años.")
print("Mi nombre es {} y tengo {} años.".format(nombre,edad))

#Programa 6 
print ("\nPrograma6")

print("12345".isdigit())
print("Hola".isalpha())
print("Python123".isalnum())
print("python".islower())
print("PYTHON".isupper())

#Programa 7
print ("\nPrograma5")

palabras=texto.split()
conteo_palabras=len(palabras)
conteo_python = texto.lower().count("python")
print(f"Numero total de palabras: {conteo_palabras}")
print(f"Veces que aparece 'Python': {conteo_python}")

print(" PRACTICA 5 \nISIS ASTRID MEMIJE PERALTA")
comentario = " Me encantó este producto y es increible, además increiblemente útil y aparte lo recomiendo mucho y deja el cabello muy suave "

#1
print("\nPunto1:"+comentario.strip())
#2
print("\nPunto2: "+comentario.replace("increiblemente", "muy"))

#3
palabras=comentario.split()
conteo_y = comentario.lower().count(" y ")
print("\nPunto3: "+f"Veces que aparece 'y': {conteo_y}")

#4
print("\nPunto4:")
print(comentario.split())

#5
conteo_p=len(palabras)
print(f"\nPunto 5: Numero total de palabras: {conteo_p}")

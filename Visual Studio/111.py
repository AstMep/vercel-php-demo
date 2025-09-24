#ISIS ASTRID MEMIJE PERALTA
#Solicite su nombre y apellido 
nombre = input("Ingrese tu nombre: ")
apellido = input("Ingrese tu apellido: ")
#Concatena ambos valores en una variable llamada nombre_completo
nombre_completo = nombre + apellido
print(nombre_completo)
#Repita el nombre completo 3 veces con un espacio entre cada repetición
eco = (nombre_completo + " ") * 3
print(eco)
#El nombre lo imprima en mayuscula
print(nombre.upper())
#El apellido lo imprima en minusculas
print(apellido.lower())
#Despliegue un mensaje en diferentes líneas: 
# Hola<nombre>
#Bienvenido al sistema
# Has ingresado correctamente
print ("Hola "+nombre+"\nBienvenido al Sistema\nHas ingresado correctamente")
#Formatee una salida usando f-strings
#Tu nombre es: y tu apellido es: Bienvenido al sistema
resultado = "La casa es azul"
print(resultado)
resultado = f"Tu nombre es: {nombre} y tu apellido es: {apellido} Bienvenido al sistema"
print(resultado)





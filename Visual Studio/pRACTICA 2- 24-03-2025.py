#Practica 2
#ISIS ASTRID MEMIJE PERALTA

nombre = input("Ingrese tu nombre: ") #En esta linea se imprime el mensaje donde también input almacena el valor de nombre
print("NOMBRE INGRESADO CORRECTAMENTE: ",nombre) #Imprime la concatenacion de mensaje y la variable nombre
edad = input("Ingresa tu edad: ")#En esta linea se imprime el mensaje donde también input almacena el valor de edad
print("EDAD INGRESADO CORRECTAMENTE: ",edad) #Imprime la concatenacion de mensaje y la variable edad
correo = input("Ingresa tu correo electronico: ")#En esta linea se imprime el mensaje donde también input almacena el valor del correro electronico
print("CORREO INGRESADA CORRECTAMENTE: ",correo.lower()) #Imprime la concatenacion de mensaje y la variable correo volviendolo minuscula con el .lower
colonia = input("Ingresa tu colonia: ") #En esta linea se imprime el mensaje donde también input almacena el valor de colonia
print("COLONIA INGRESADA CORRECTAMENTE: ",colonia)#Imprime la concatenacion de mensaje y la variable colonia
telefono= input("Ingresa tu telefono: ")#En esta linea se imprime el mensaje donde también input almacena el valor de telefono
print("TELEFONO INGRESADO CORRECTAMENTE: ",telefono) #Imprime la concatenacion de mensaje y la variable telefono
#AQUI SE CONCATENA  LAS VARIABLES Y LOS MENSIAJES CORRESPONDIENTES           
print("GRACIAS POR LLENAR LOS DATOS DEL FORMULARIO, LOS DATOS QUE INGRESASTE SON:\nNOMBRE: "+nombre+"            COLONIA: "+colonia+"\nEDAD: "+edad+"         TELEFONO: "+telefono+"\nCORREO ELECTRONICO: "+correo.lower())


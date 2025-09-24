# Examen

nombre= (input(" Ingrese su nombre: "))
edad= (input("Ingrese su edad: "))
ciudad = (input("Ingrese su ciudad: "))
pasatiempo = (input("Ingrese su pasatiempo: "))

print("\n"+nombre+" tiene "+edad+" años, vive en "+ciudad+" y le gusta "+pasatiempo)

sndjf ="\n"+ nombre+" tiene "+edad+" años, vive en "+ciudad+" y le gusta "+pasatiempo+"."
sndk =nombre+" tiene "+edad+" años, vive en "+ciudad+" y le gusta "+pasatiempo+"."

print(sndjf.lower())
print(sndjf.upper())

palabras= sndjf.split()
conteo_palabras=len(palabras)
print(f"Numero total de palabras: {conteo_palabras}")

print(sndjf.replace( pasatiempo," descubrir cosas nuevas "))

eco = (sndk+ " - ") *4 
print(eco)
#ISIS ASTRID MEMIJE PERALTA
# 22320964
# PTRACTICA 5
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
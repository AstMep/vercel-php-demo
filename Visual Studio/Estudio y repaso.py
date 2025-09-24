#   El TEC realizó una encuesta entre sus estudiantes para conocer sus preferencias sobre los lenguajes de programación. 
#Se obtuvieron los siguientes resultados:

Grupo_python_Fans = {'Emilio', 'Guadalupe', 'David', 'Alexis', 'Vianey', 'Alexandra', 'Giovanny','Milka'}
Grupo_Java_Fans ={'Paul', 'Luis','Isis', 'Milka', 'Ame', 'Martin','Astrid','Sarahi','Alexa','Alexis'}

#A. ¿Cuántos alumnos prefieren al menos un lenguaje?
Respuesta1 = Grupo_python_Fans| Grupo_Java_Fans

#B. ¿Cuántos alumnos prefieren ambos lenguajes?

Respuesta2 = Grupo_python_Fans&Grupo_Java_Fans

#C. ¿Cuántos alumnos prefieren solo Python?
Respuesta3 = Grupo_python_Fans-Grupo_Java_Fans

#D. ¿Cuántos alumnos prefieren solo Java?
Respuesta4= Grupo_Java_Fans- Grupo_python_Fans

#E El número total de alumnos que hicieron la encuesta

print(" El resultado del inciso A es ", Respuesta1)
print(" El resultado del inciso B es ", Respuesta2)
print(" El resultado del inciso C es ", Respuesta3)
print(" El resultado del inciso D es ", Respuesta4)
print(" El resultado del inciso E es ", (len(Respuesta1)))

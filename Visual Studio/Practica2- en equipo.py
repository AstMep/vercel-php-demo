#Ejemplo de Unión
A={1.2,2.5,3.6,4.7}
B={1.3,2.4,3.6,4.7}
C={'m','b', 'p','u'}
D={'n', 'b','a', 'u'}
E={'Alexa','Maria','Jessica','Merino','Roa','Milka'}
F={'Astrid','Graciela','Luisa','Merino','Roa','Milka'}

union= C|B
union1= A.union(B,C)
union2= A|B|C

print("La unión del conjunto C y B es",union)
print("La unión del conjunto A , B y C es",union1)
print("La unión del conjunto A , B y C es",union2)

#Ejemplo de intersección 
cruce = A.intersection(B)
cruce1 = C. intersection (D)
cruce2 = E&F

print("La intersección del conjunto A y B es",cruce)
print("La intersección del conjunto C y D es",cruce1)
print("La intersección del conjunto A y B es",cruce2)

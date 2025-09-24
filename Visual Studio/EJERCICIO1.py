#Ejemplo de Unión
A={1,2,3,4}
B={3,4,5,6}
C={'manzana','banana', 'pera','uva'}
D={'banana', 'kiwi','uva', 'mango'}
E={3,5,6,7,8,9}

union=A.union(B)
union1 = C.union (D)
union2= A.union(C)
union3= A.union (D)
union4 = A|B
union5= C|B
union6= A.union(B,C)
union7= A|B|C

print("La unión del conjunto A y B es",union)
print("La unión del conjunto C y D es",union1)
print("La unión del conjunto A y C es",union2)
print("La unión del conjunto A y D es",union3)
print("La unión del conjunto A y B es",union4)
print("La unión del conjunto C y B es",union5)
print("La unión del conjunto A , B y C es",union6)
print("La unión del conjunto A , B y C es",union7)

#Ejemplo de intersección 
cruce = A.intersection(B)
cruce1 = B. intersection (D)
cruce2 = A&B
cruce3 = A&B&C
cruce4 = A.intersection(B,E)

print("La intersección del conjunto A y B es",cruce)
print("La intersección del conjunto B y D es",cruce1)
print("La intersección del conjunto A y B es",cruce2)
print("La intersección del conjunto A , B y C es",cruce3)
print("La intersección del conjunto A,B y E  es",cruce4)
#print ("La intersección del conjunto A,B y C es ",cruces)
A={1,2,3,4}
B={3,4,5,6,7}
C={1,2,2,3,3,3}
D= set()
#Elementos repetidos
print(C)
#diferencia
resta= A - B
resta1= A.difference(B)
resta2= B-A
resta3= D-A

print("La resta de A-B es ",resta)
print ("La resta de A-B es ",resta1)
print ("La resta de B-A es ",resta2)
print ("La resta de D-A es ",resta3)

#Verificar si un elemento pertenece a un conjunto 
print(2 in A)
print(5 in B)
print(2 in B)
print(8 in C)

#Contar elementos de un conjunto 
print (len(A))
print(len(C))
print(len(D))

#Operaciones Combinadas
G= {10,20,30,40}
H = {30,40,50,60}
I = { 70,80,90}
resultado=(A&B) | C
print (resultado)
resultado1 = (H - G)|I
print (resultado1)
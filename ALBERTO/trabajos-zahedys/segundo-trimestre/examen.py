#Escribir un programa que lea por teclado dos listas de igual tamaño y cree una tercera lista con la multiplicación de las otras dos, y muestre por pantalla las 3 listas.
resp = int(input("cuantos numeros va a tener sus listas?: "))
numeros1 = []
numeros2 = []
numeros3 = [] 
for i in range(1, resp + 1):
    num = int(input(f"escriba su numero de la lista1 en la posicion {i}: "))
    numeros1.append(num)
    num2 = int(input(f"escriba su numero de la lista2 en la posicion {i}: "))
    numeros2.append(num2)
    multi = num * num2
    numeros3.append(multi)
print(numeros1)
print(numeros2)
print(numeros3)
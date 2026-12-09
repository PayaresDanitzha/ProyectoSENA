lista = []
rang = int(input("ingrese el rango de la lista: "))
for i in range(rang):
    elemento = input("ingrese el elemento {}: ".format(i + 1))
    lista.append(elemento)
print("su lista es {}".format(lista))
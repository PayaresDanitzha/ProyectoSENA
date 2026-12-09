dic = {}
resp = input("quiere agregar frutas al diccionario? si/no: ")
while resp == "si":
    frut = input("cual es la fruta?: ")
    pre = int(input(f"cual es el precio de la fruta {frut}: "))
    dic[frut] = pre
    resp = input("quiere ingresar otra fruta? si/no: ")
print(dic)
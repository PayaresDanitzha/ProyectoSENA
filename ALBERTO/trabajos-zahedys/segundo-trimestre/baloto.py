gan = []
aux = 0
for i in range(6):
    gan.append(int(input("esccriba los numeros ganadores del baloto:")))
    aux = aux + 1
for j in range(aux):
    for t in range(0, aux - j - 1):

        if gan[t] > gan[t + 1]:
            tem = gan[t]
            gan[t] = gan[t + 1]
            gan[t +1] = tem
print(f"los numeros de menor a mayor son: {gan}")
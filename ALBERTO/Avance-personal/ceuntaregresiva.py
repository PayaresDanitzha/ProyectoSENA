import time
seg = int(input("ingrese el tiempo en segundos: "))
while seg > 0:
    print(seg)
    seg -= 1
    time.sleep(1)
print("Tiempo terminado")
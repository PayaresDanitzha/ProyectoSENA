pre = 30000
print("binevenido al circo LOS INTREPIDOS")
boletas = int(input("cuantas entras va comprar maximo 4: "))
pago = boletas * pre
if boletas >= 5:
    print("no se pueden comprar mas de 4 entradas")
if boletas == 1:
    if boletas == 1:
     print(f"el valor total a pagar es de {pago}")
     print("gracias por su compra")
elif boletas == 2:
     descuento = pago * 0.10
     valorpagar = pago -descuento
     print(f"su valor a pagar es de {valorpagar}")
     print("gracias por su compra")
elif boletas == 3:
     descuento = pago * 0.15
     valorpagar = pago - descuento
     print(f"el valor total a pagar es de {valorpagar}")
     print("gracias por su compra")
elif boletas == 4:
    descuento = pago * 0.20
    valorpagar = pago - descuento
    print(f"su valor a pagar es de {valorpagar}")
    print("gracias por su compra")
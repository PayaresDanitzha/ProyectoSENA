contadorniños = 0
contadoradolecentes = 0
contadorjoven = 0
contadoradulto = 0
contadoranciano = 0
for i in range(20):
   edad = int(input("escriba su edad: "))
   if edad >= 7 and edad <= 12:
      contadorniños += 1
   if edad >=13 and edad <= 17:
      contadoradolecentes += 1
   if edad >= 18 and edad <= 29:
      contadorjoven += 1
   if edad >=30 and edad <= 59:
      contadoradulto += 1
   if edad <= 7:
      print("ERROR, ingrese un rango de edad valido")
   if edad >= 60:
      contadoranciano += 1
print(f"en el rango de 7 a 12 hay {contadorniños}")
print(f"en el rango de edad de 13 a 17 hay {contadoradolecentes}")
print(f"en el rango de edad de 18 a 29 hay {contadorjoven}")
print(f"en el rango de edad de 30 a 59 hay {contadoradulto}")
print(f"en el rango de edad de 60 en adelante hay {contadoranciano}")
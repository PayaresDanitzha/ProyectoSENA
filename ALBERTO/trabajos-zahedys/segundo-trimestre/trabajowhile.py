contalum = 0
contmayores = 0
contaltos = 0
sumaedades = 0
sumaaltura = 0
while(sumaedades <= 100):
    edad = int(input(f"escriba su edad porfa {contalum + 1}: "))
    alt = float(input(f"escriba su estatura {contalum + 1}"))
    sumaedades += edad 
    sumaaltura += alt
    contalum += 1
    if edad > 18:
        contmayores = contmayores + 1
    if alt >= 1.75:
        contaltos = contaltos + 1

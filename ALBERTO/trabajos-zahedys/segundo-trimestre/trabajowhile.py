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
if contalum > 0:
    edad_media = sumaedades / contalum
    estatura_media = sumaaltura / contalum

    print("resultados de los valores")
    print(f"suma total de edades alcanzada: {sumaedades}")
    print(f"edad media: {edad_media:.2f} años")
    print(f"estatura media: {estatura_media:.2f} metros")
    print(f"alumnos mayores de 18 años: {contmayores}")
    print(f"alumnos que miden mas de 1.75m: {contaltos}")
else:
    print("no se ingresaron datos de alumnos")
import random
numero_secreto = random.randint(1, 100)
intento = 0
while True:
     try:
        guess = int(input("Adivina el número (1-100): "))
        intento += 1
        if guess < numero_secreto:
            print("El número es mayor.")
        elif guess > numero_secreto:
            print("El número es menor.")
        else:
            print(f"¡Correcto! Adivinaste el número en {intento} intentos.")
            break
     except ValueError:
        print("Por favor, ingresa un número válido.")
suma = 0
conteo = 0

while True:
    num = float(input("Ingresa un número positivo (negativo para terminar): "))
    if num < 0:
        break
    suma += num
    conteo += 1

if conteo > 0:
    media = suma / conteo
    print(f"La media de los números positivos ingresados es: {media}")
else:
    print("No se ingresaron números positivos.")
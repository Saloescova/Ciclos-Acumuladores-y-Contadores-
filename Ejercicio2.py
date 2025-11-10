'''Realice un programa que pida al usuario 10 números enteros (debe leerlos uno a
uno), y luego muestre en pantalla la suma de todos los números ingresados por el
usuario.'''

contador = 0
suma = 0

while contador < 10:
    numero = int(input("Ingrese un número entero: "))
    suma += numero
    contador += 1
print("La suma de los 10 números ingresados es:", suma)
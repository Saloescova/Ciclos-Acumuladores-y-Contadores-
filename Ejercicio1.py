'''Realice un programa que sume los números impares entre el 0 y el 30 e imprima el
resultado de la suma.'''

numero=0
suma_impares = 0

while numero <=30:
    if numero % 2 != 0:
        suma_impares += numero
    numero += 1
print("La suma de los números impares entre 0 y 30 es:",suma_impares)
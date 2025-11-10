'''Realice un programa que le pida al usuario 10 nombres, y cuente cuantas veces
escribió el nombre “Juan” (valide para que cuente a Juan, sin importar los cambios
tipográficos de mayúsculas o minúsculas).'''


Contador =1
acumulador = 0

while Contador <=5:
    nombre = input("Ingrese su nombre: ").upper()
    if nombre == "JUAN":
        acumulador +=1
    Contador +=1
print("El nombre Juan fue digitado:",acumulador, "Veces")
    
    
'''¿Recuerdas el juego de apostar un dinero y que dados 3 números ganaba 3 veces lo
apostado, una vez y media, o perdía todo? Te propongo un reto, que tal si tomamos
ese juego, y lo organizamos para que el usuario al correrlo pueda jugar 5 veces y
luego de esas 5 veces le mostremos con cuánto dinero terminó.'''

import random

dinero = float(input("Con cuanto dinero quieres empezar a jugar?: "))
total = dinero
ronda = 1

while ronda <= 5:
    
    print(f"---Ronda {ronda}---")
    apuesta = float (input("cuanto quieres apostar?: "))
    
    if apuesta > total:
        print("lo lamento no puedes apostar mas de lo que tienes")
        
    n1 = random.randint(1,6)
    n2 = random.randint(1,6)
    n3 = random.randint(1,6)
        
    print("------------------------------------------------")
    print(f"Números:{n1},{n2},{n3}")
    print("------------------------------------------------")
    
    if n1== n2 == n3:
        ganancia = apuesta * 3
        total += ganancia
        print(f"GUAU!!! triple ganaste: {ganancia}")
        print("------------------------------------------------")
        
    elif n1 == n2 or n2 == n3 or n1 == n3:
        ganancia = apuesta *1.5
        total += ganancia
        print(f"Alucinante!! Doble Ganaste: {ganancia}")
        print("------------------------------------------------")
    else:
        total -= apuesta
        print("Oh perdiste la apuesta :c")
        print("------------------------------------------------")
        
        print(f"Tu saldo actual es: {total}")
        ronda += 1
        print("------------------------------------------------")
        
        print(f"Empezaste con {dinero} y terminaste con {total} felicidades, apuesta de nuevo quien sabe que podria pasar..?")
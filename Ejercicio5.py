'''Realice un programa que lea N empleados de una fábrica, y a cada uno le pida,
nombre, edad, salario, gastos mensuales.
a. Muestre cuánto suma el salario resultante (salario – gastos mensuales) de
todos empleados.
b. Indique a cuántos empleados, sus gastos superan el salario.'''

n= int(input("Cuantos empleados deseas registrar? "))

sumaresultado = 0
contador = 1
gastos = 0

while contador <=n:
    print(f"__empleado {contador}__")
    nom = input("nombre: ")
    edad = int(input("edad: "))
    salario = float(input("salario: "))
    gastomensual = float(input("gastos mensuales: "))
    
    resultado = salario - gastomensual
    sumaresultado += resultado
    
    if gastomensual > salario:
      gastos += 1
    contador +=1
    
    print("---resultados ---")
    print(f"La suma total de salario - gastos de todos los empleados es: {sumaresultado}")
    print(f"cantidad de empleados a los cuales sus gastos superan su salario: {gastos}")
    
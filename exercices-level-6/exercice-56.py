'''Escribir un programa que pregunte al usuario los números ganadores de 
la lotería primitiva, los almacene en una lista y los muestre por pantalla ordenados de menor a mayor. '''

n_ganador = input("cuales son los numeros ganadores de la loteria primitiva? ")

numeros_ganadores = n_ganador.split(",")

for n in numeros_ganadores:
    print(n)
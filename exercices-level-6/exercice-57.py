'''Escribir un programa que almacene en una lista los números del 1 al 10 y los muestre 
por pantalla en orden inverso separados por comas.'''


nums = [1,2,3,4,5,6,7,8,9,10]

for n in nums[::-1]: 
    print(n, end=",")
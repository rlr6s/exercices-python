'''Escribir un programa que pida al usuario una palabra y muestre por pantalla si es un palíndromo.'''

palabra = input("ingrese una palabra: ")

if palabra == palabra[::-1]:
    print(f"{palabra} es un palindromo")
else:
    print(f"{palabra} no es un palindromo") 
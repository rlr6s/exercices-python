'''Escribir un programa que guarde en una variable el
 diccionario {'Euro':'€', 'Dollar':'$', 'Yen':'¥'}, pregunte al 
 usuario por una divisa y muestre su símbolo o un mensaje de aviso si la divisa no está en el diccionario.'''

import sys
divisas = {'Euro':'€', 'Dollar':'$', 'Yen':'¥'}

user_div = input("ingrese una divisa: ").capitalize()

if user_div not in divisas: 
    sys.exit("esta divisa no esta disponible")
    
print(divisas[user_div])
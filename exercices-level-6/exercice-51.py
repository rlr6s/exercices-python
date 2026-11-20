'''Escribir un programa en el que se pregunte al usuario por una frase y una letra, 
y muestre por pantalla el número de veces que aparece la letra en la frase.'''

text = input("Ingrese una frase: ")
letter = input("Ingrese una letra: ")

if len(letter) != 1:
    print("Por favor, introduce exactamente una letra.")
else:
    apariciones = text.count(letter)
    print(f"aparece {apariciones} veces")

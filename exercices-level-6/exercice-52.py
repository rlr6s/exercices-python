'''Escribir un programa que muestre el eco de todo lo que el usuario introduzca
hasta que el usuario escriba “salir” que terminará.'''


while True:
    eco = input("ingrese una frase: ")

    if eco == "salir":
        break 
    
    print(eco)
    
    
    
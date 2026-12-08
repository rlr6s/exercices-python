'''Escribir un programa que pregunte al usuario su nombre, edad, dirección y teléfono y
 lo guarde en un diccionario. Después debe mostrar por pantalla el mensaje <nombre> tiene <edad> años,
  vive en <dirección> y su número de teléfono es <teléfono>.'''
  

name = input("cual es tu nombre? ")
age = int(input("cual es tu edad? "))
address = input("cual es tu direccion? ")
phone_number = input("cual es tu telefono? ")

user = {"name": name, "age": age, "address": address, "phone number": phone_number}

print(f"{user['name']} tiene {user['age']} años, vive en {user['address']} y su número de teléfono es {user['phone number']}.")
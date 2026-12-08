'''Escribir un programa que almacene las asignaturas de un curso 
(por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, 
pregunte al usuario la nota que ha sacado en cada asignatura y elimine de la lista
 las asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas
  que el usuario tiene que repetir.'''
  
  


materias = ["matematicas", "fisica", "historia", "lengua"]

for materia in materias[:]: # se usa [:] para iterar sobre una copia y poder eliminar elementos de la original si que se salte ninguno
    nota = int(input(f"cual es tu nota en {materia}? "))
   
    if not nota >= 7:
      continue
    else:
      materias.remove(materia)

print(f"tienes que repetir estas materias: {materias}")

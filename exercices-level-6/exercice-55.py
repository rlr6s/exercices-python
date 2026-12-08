'''Escribir un programa que almacene las asignaturas de un curso
 (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, 
 pregunte al usuario la nota que ha sacado en cada asignatura, y después las muestre por pantalla 
 con el mensaje En <asignatura> has sacado <nota> donde <asignatura> es cada una des las asignaturas
  de la lista y <nota> cada una de las correspondientes notas introducidas por el usuario.'''
  
  
materias = ["matematicas", "historia", "Fisica", "lengua"]
notas_materias = {}

for materia in materias:
    notas_materias[materia] = float(input(f"cual es tu nota en {materia}? "))
    
print()

for asignatura, nota in notas_materias.items():
    print(f"en {asignatura} has sacado {nota}")
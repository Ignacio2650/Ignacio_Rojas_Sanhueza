print('Hola mundo - Proyecto Carrera')


import os

nombre = "IGNACIO"
apellido = "ROJAS"

directorio = "./logs"  

archivos_log = [f for f in os.listdir(directorio) if f.endswith(".log")]

for i, archivo in enumerate(archivos_log, start=1):
    ruta_vieja = os.path.join(directorio, archivo)
    nuevo_nombre = f"{nombre}_{apellido}_{i}.log"
    ruta_nueva = os.path.join(directorio, nuevo_nombre)
    os.rename(ruta_vieja, ruta_nueva)
    print(f"{archivo} -> {nuevo_nombre}")

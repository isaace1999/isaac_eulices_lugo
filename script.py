import os

# Ruta donde se encuentran los archivos .log
ruta = "./week3/logs-test"
nombre = "Isaac_Lugo"

# Listar solo archivos .log
archivos_log = [f for f in os.listdir(ruta) if f.endswith(".log")]

# Ordenar para asegurar numeración consistente
archivos_log.sort()

# Renombrar con formato nombre_apellido_<n>.log
for i, archivo in enumerate(archivos_log, start=1):
    nuevo_nombre = f"{nombre}_{i}.log"
    ruta_antigua = os.path.join(ruta, archivo)
    ruta_nueva = os.path.join(ruta, nuevo_nombre)
    os.rename(ruta_antigua, ruta_nueva)
    print(f"Renombrado: {archivo} → {nuevo_nombre}")

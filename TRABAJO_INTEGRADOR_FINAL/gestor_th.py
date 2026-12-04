# BLOQUE 1 · DATOS Y ESTRUCTURA
# Gestor de solicitudes y procesos de Talento Humano

import csv

# TUPLAS
ESTADOS_PERMITIDOS = ("Pendiente", "En proceso", "Finalizada", "Cancelada")
PRIORIDADES_PERMITIDAS = ("Alta", "Media", "Baja")

# Covertir Sí/No a booleano
def convertir_a_booleano(valor):
    texto = valor.strip().lower()
    return texto in ("Sí", "si")

#leer el archivo CSV
def cargar_registros(solicitudes_csv):
    solicitudes = []
    with open(solicitudes_csv, mode='r', encoding='utf-8-sig') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:       #recorrer cada fila una por una
            # strip() para eliminar espacios sobrantes
            # capitalize() para poner la primera letra en mayúscula
            fila["id_registro"] = fila["id_registro"].strip().capitalize()
            fila["actividad"] = fila["actividad"].strip().capitalize()
            fila["area"] = fila["area"].strip().capitalize()
            fila["categoria"] = fila["categoria"].strip().capitalize()
            fila["prioridad"] = fila["prioridad"].strip().capitalize()
            fila["estado"] = fila["estado"].strip().capitalize()

           #CONVERSIÓN DE TIPOS
            fila["dias_gestion"] = int(fila["dias_gestion"])
            fila["horas_dedicadas"] = float(fila["horas_dedicadas"])
            fila["requiere_seguimiento"] = convertir_a_booleano(fila["requiere_seguimiento"])
    
            solicitudes.append(fila)
    return solicitudes

# CONJUNTOS
def categorias_unicas(registros):
    categorias = set()
    for registro in registros:
        categorias.add(registro["categoria"])      # add() para ignorar duplicados
    return categorias

def areas_unicas(registros):
    areas = set()
    for registro in registros:
        areas.add(registro["area"])
    return areas

# PROBAR BLOQUE
# PASO 5. Probar el bloque
registros = cargar_registros("solicitudes.csv")

print("Total de registros leídos:", len(registros))
print("Primer registro:", registros[0])
print("Tipo de dias_gestion:", type(registros[0]["dias_gestion"]))
print("Tipo de horas_dedicadas:", type(registros[0]["horas_dedicadas"]))
print("Tipo de requiere_seguimiento:", type(registros[0]["requiere_seguimiento"]))
print("Estados permitidos:", ESTADOS_PERMITIDOS)
print("Categorías únicas:", categorias_unicas(registros))
print("Áreas únicas:", areas_unicas(registros))

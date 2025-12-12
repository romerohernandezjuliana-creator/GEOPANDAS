import json

# Cargar datos
with open("barriolegalizado.json", "r", encoding="utf-8") as f:
    contenido = json.load(f)

print("="*50)

# DETECTAR ESTRUCTURA AUTOMÁTICAMENTE
# Caso más común: contenido directo con localidad y nombre
if isinstance(contenido, list):
    datos = contenido
elif isinstance(contenido, dict) and "features" in contenido:
    datos = [item.get("properties", item) for item in contenido["features"]]
else:
    datos = [contenido]

# Buscar columnas
columnas = {}
for registro in datos:
    if isinstance(registro, dict):
        for clave in registro.keys():
            clave_lower = clave.lower()
            if "localidad" in clave_lower or "codigo" in clave_lower:
                columnas["localidad"] = clave
            if "nombre" in clave_lower or "barrio" in clave_lower:
                columnas["nombre"] = clave

print("Estructura detectada:")
print(f"- Columna localidad: {columnas.get('localidad', 'NO ENCONTRADA')}")
print(f"- Columna nombre: {columnas.get('nombre', 'NO ENCONTRADA')}")

# Si no encuentra, mostrar primeras claves
if not columnas:
    print("\nPrimer registro:", datos[0] if datos else "Vacío")

# Pedir localidad
localidad = input("\nIngresa localidad: ")

# Filtrar
resultados = []
for registro in datos:
    if isinstance(registro, dict):
        valor_localidad = registro.get(columnas.get("localidad", ""), "")
        if str(valor_localidad) == localidad:
            nombre = registro.get(columnas.get("nombre", ""), "Sin nombre")
            resultados.append(nombre)

# Mostrar
print(f"\nBarrios en localidad {localidad}:")
for i, barrio in enumerate(resultados, 1):
    print(f"{i}. {barrio}")

print(f"\nTotal: {len(resultados)} barrios")
import geopandas as gpd
import matplotlib.pyplot as plt
from cargar_archivo import cargar_archivo
from mostrar_archivo import mostrar_archivo
from mostrar_mapa import mostrar_mapa
from mostrar_datos import mostrar_datos

# Cargar datos
my_gdf = cargar_archivo("barriolegalizado.json")

# Mostrar información
mostrar_archivo(my_gdf)
mostrar_mapa(my_gdf)
mostrar_datos(my_gdf)

# Nueva función para filtrar
def filtrar_por_localidad(gdf):
    print("\n" + "="*30)
    print("FILTRAR POR LOCALIDAD")
    print("="*30)
    
    # Mostrar localidades disponibles
    localidades = sorted(gdf['CODIGO_LOCALIDAD'].unique())
    print("Códigos disponibles:", ", ".join(localidades))
    
    # Pedir localidad
    localidad = input("\nIngresa el código: ")
    
    # Filtrar
    filtrado = gdf[gdf['CODIGO_LOCALIDAD'] == localidad]
    
    # Mostrar barrios
    print(f"\nBarrios en localidad {localidad}:")
    for barrio in filtrado['NOMBRE']:
        print(f"  - {barrio}")
    
    print(f"\nTotal: {len(filtrado)} barrios")
    
    return filtrado

# Usar la función
barrios_filtrados = filtrar_por_localidad(my_gdf)

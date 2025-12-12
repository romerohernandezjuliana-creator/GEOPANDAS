def mostrar_datos(gdf):
    if "NOMBRE" in gdf.columns and "CODIGO_LOCALIDAD" in gdf.columns:
        columnas = ["NOMBRE", "CODIGO_LOCALIDAD"]
        filtrado = gdf[columnas]
        print(filtrado.head())
    else:
        print(gdf.head())
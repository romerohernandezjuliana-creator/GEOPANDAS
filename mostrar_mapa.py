import matplotlib.pyplot as plt

def mostrar_mapa(gdf):
    # Crear la figura y el eje
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Dibujar el mapa
    gdf.plot(ax=ax, color='lightblue', edgecolor='black', linewidth=0.5)
    
    # Configuraciones
    ax.set_title("Mapa de Barrios Legalizados", fontsize=16, fontweight='bold')
    ax.set_xlabel("Coordenada X")
    ax.set_ylabel("Coordenada Y")
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # Guardar imagen
    plt.tight_layout()
    plt.savefig('mapa_resultado.png', dpi=150, bbox_inches='tight')
    print("✓ Mapa guardado como 'mapa_resultado.png'")
    print("  Abre el archivo para ver el mapa.")
    
    plt.close()  # Cerrar figura para liberar memoria
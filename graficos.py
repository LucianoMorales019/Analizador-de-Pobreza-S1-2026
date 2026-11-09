"""
graficos.py
Módulo propio para la generación y guardado de visualizaciones 
en formato PNG a partir del dataset de Pobreza (INDEC 1S 2026).
"""

import logging
import os
import matplotlib.pyplot as plt
import pandas as pd

# Configuración del registro de logs
logging.basicConfig(
    filename="analisis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def asegurar_carpeta_graficos(ruta_carpeta: str = "graficos") -> None:
    """Verifica la existencia de la carpeta de destino y la crea si no existe."""
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta, exist_ok=True)
        logging.info(f"Carpeta creada automáticamente: {ruta_carpeta}")


def graficar_barras_region(df: pd.DataFrame, ruta_salida: str = "graficos/barras_region.png") -> bool:
    """
    Genera un gráfico de barras del porcentaje promedio de incidencia de la pobreza 
    según la región geográfica y lo guarda como PNG.
    """
    if df is None or df.empty:
        logging.error("Intento de generar gráfico de barras con dataset vacío.")
        print("\n[Error] Primero debe cargar el dataset.")
        return False

    try:
        asegurar_carpeta_graficos()
        
        # Filtrar registros de Pobreza en Personas
        df_pobreza = df[(df["indicador"] == "Pobreza") & (df["unidad"] == "Personas")]
        if df_pobreza.empty:
            df_pobreza = df # Fallback en caso de que varíe el filtro

        # Promedio de incidencia por región
        promedios_region = df_pobreza.groupby("region")["incidencia_pct"].mean().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))
        barras = plt.bar(promedios_region.index, promedios_region.values, color="steelblue", edgecolor="black")
        
        plt.title("Incidencia Promedio de la Pobreza por Región (INDEC 1S 2026)", fontsize=13, fontweight="bold")
        plt.xlabel("Región Geográfica", fontsize=11)
        plt.ylabel("Incidencia (%)", fontsize=11)
        plt.xticks(rotation=30, ha="right")
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        # Agregar etiquetas de valor en cada barra
        for barra in barras:
            height = barra.get_height()
            plt.text(barra.get_x() + barra.get_width()/2., height + 0.5,
                     f"{height:.1f}%", ha="center", va="bottom", fontsize=9)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Gráfico de barras guardado con éxito en: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar gráfico de barras: {e}")
        print(f"\n[Error] No se pudo generar el gráfico de barras: {e}")
        return False


def graficar_histog_incidencia(df: pd.DataFrame, ruta_salida: str = "graficos/histog_incidencia.png") -> bool:
    """
    Genera un histograma con la distribución del porcentaje de incidencia 
    de pobreza/indigencia y lo guarda como PNG.
    """
    if df is None or df.empty:
        logging.error("Intento de generar histograma con dataset vacío.")
        print("\n[Error] Primero debe cargar el dataset.")
        return False

    try:
        asegurar_carpeta_graficos()

        plt.figure(figsize=(9, 5))
        plt.hist(df["incidencia_pct"].dropna(), bins=15, color="coral", edgecolor="black", alpha=0.85)

        plt.title("Distribución de Frecuencias de la Incidencia (%)", fontsize=13, fontweight="bold")
        plt.xlabel("Porcentaje de Incidencia (%)", fontsize=11)
        plt.ylabel("Cantidad de Aglomerados / Registros", fontsize=11)
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Histograma guardado con éxito en: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar histograma: {e}")
        print(f"\n[Error] No se pudo generar el histograma: {e}")
        return False


# Bloque de pruebas internas (sanity check)
if __name__ == "__main__":
    print("--- PRUEBAS INTERNAS DE GRAFICOS.PY ---")
    from analisis import cargar_dataset
    df_prueba = cargar_dataset("data/pobreza_indec_1s2026_aglomerados.csv")
    
    if df_prueba is not None:
        if graficar_barras_region(df_prueba) and graficar_histog_incidencia(df_prueba):
            print("[Éxito] Gráficos de prueba generados correctamente en la carpeta 'graficos/'.")
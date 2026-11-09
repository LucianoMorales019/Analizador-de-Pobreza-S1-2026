"""
graficos.py
Módulo para la generación de gráficos PNG a partir del dataset del INDEC.
Filtra correctamente agregados totales para garantizar rigor estadístico.
"""

import logging
import os
import matplotlib.pyplot as plt
import pandas as pd

logging.basicConfig(
    filename="analisis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def asegurar_carpeta_graficos(ruta_carpeta: str = "graficos") -> None:
    """Crea la carpeta de destino si no existe."""
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta, exist_ok=True)
        logging.info(f"Carpeta creada automáticamente: {ruta_carpeta}")


def graficar_barras_region(df: pd.DataFrame, ruta_salida: str = "graficos/barras_region.png") -> bool:
    """
    Genera un gráfico de barras con la incidencia promedio de pobreza por región.
    Excluye la categoría 'Total' para evitar sesgos de doble contabilización.
    """
    if df is None or df.empty:
        logging.error("Intento de graficar con dataset vacío o nulo.")
        print("\n[Error] Debe cargar el dataset antes de generar gráficos.")
        return False

    try:
        asegurar_carpeta_graficos()

        # 1. Filtrar solo Pobreza en Personas
        df_pobreza = df[(df["indicador"] == "Pobreza") & (df["unidad"] == "Personas")]

        # 2. EXCLUIR la categoría 'Total' para comparar solo regiones reales
        df_regionales = df_pobreza[df_pobreza["region"] != "Total"]

        # 3. Agrupar por región y calcular el promedio
        promedios = df_regionales.groupby("region")["incidencia_pct"].mean().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))
        barras = plt.bar(promedios.index, promedios.values, color="steelblue", edgecolor="black")

        plt.title("Incidencia Promedio de la Pobreza por Región (Excluye Totales)", fontsize=12, fontweight="bold")
        plt.xlabel("Región Geográfica", fontsize=10)
        plt.ylabel("Incidencia en Personas (%)", fontsize=10)
        plt.xticks(rotation=30, ha="right")
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        # Agregar etiquetas sobre cada barra
        for barra in barras:
            h = barra.get_height()
            plt.text(barra.get_x() + barra.get_width() / 2.0, h + 0.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=9)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Gráfico de barras corregido guardado en: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar gráfico de barras: {e}")
        print(f"\n[Error] Ocurrió un fallo al generar el gráfico de barras: {e}")
        return False


def graficar_histog_incidencia(df: pd.DataFrame, ruta_salida: str = "graficos/histog_incidencia.png") -> bool:
    """
    Genera un histograma de frecuencias de la incidencia de Pobreza en Personas.
    Filtra los datos para evaluar una única población homogénea por aglomerado.
    """
    if df is None or df.empty:
        logging.error("Intento de generar histograma con dataset vacío.")
        print("\n[Error] Debe cargar el dataset antes de generar gráficos.")
        return False

    try:
        asegurar_carpeta_graficos()

        # Filtrar solo Pobreza en Personas y excluir las filas de totales generales
        df_filtrado = df[
            (df["indicador"] == "Pobreza") & 
            (df["unidad"] == "Personas") & 
            (df["region"] != "Total") &
            (~df["area_geografica"].str.contains("Total", case=False, na=False))
        ]

        serie_pct = df_filtrado["incidencia_pct"].dropna()

        plt.figure(figsize=(9, 5))
        plt.hist(serie_pct, bins=10, color="coral", edgecolor="black", alpha=0.85)

        plt.title("Distribución de la Incidencia de Pobreza por Aglomerado (Personas)", fontsize=12, fontweight="bold")
        plt.xlabel("Porcentaje de Pobreza (%)", fontsize=10)
        plt.ylabel("Cantidad de Aglomerados Urbanos", fontsize=10)
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Histograma corregido guardado en: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar histograma: {e}")
        print(f"\n[Error] Ocurrió un fallo al generar el histograma: {e}")
        return False


if __name__ == "__main__":
    print("--- PRUEBAS DE GRAFICOS.PY (CORREGIDO) ---")
    from analisis import cargar_dataset
    df_test = cargar_dataset("data/pobreza_indec_1s2026_aglomerados.csv")
    if df_test is not None:
        graficar_barras_region(df_test)
        graficar_histog_incidencia(df_test)
        print("[Éxito] Gráficos regenerados y guardados en 'graficos/'.")
"""
graficos.py
Módulo para la generación de gráficos PNG a partir del dataset del INDEC.
Usa la columna 'nivel' para no mezclar regiones, aglomerados y totales.
"""

import logging
import os
import matplotlib.pyplot as plt
import pandas as pd

# La configuración del log se define una sola vez en main.py.


def asegurar_carpeta_graficos(ruta_carpeta: str = "graficos") -> None:
    """Crea la carpeta de destino si no existe."""
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta, exist_ok=True)
        logging.info(f"Carpeta creada automáticamente: {ruta_carpeta}")


def graficar_barras_region(
        df: pd.DataFrame,
        ruta_salida: str = "graficos/barras_region.png") -> bool:
    """
    Genera un gráfico de barras con la incidencia de pobreza por región.
    Usa solo las filas de nivel 'Región', que traen el dato oficial de
    cada región, para no promediarlas junto con sus aglomerados.
    """
    if df is None or df.empty:
        logging.error("Intento de graficar con dataset vacío o nulo.")
        print("\n[Error] Debe cargar el dataset antes de generar gráficos.")
        return False

    try:
        asegurar_carpeta_graficos()

        # 1. Filtrar solo Pobreza en Personas
        df_pobreza = df[
            (df["indicador"] == "Pobreza") & (df["unidad"] == "Personas")
        ]

        # 2. Solo filas de región (sin aglomerados ni totales)
        df_regionales = df_pobreza[df_pobreza["nivel"] == "Región"]

        # 3. Agrupar por región (una fila por región) y ordenar
        promedios = (
            df_regionales.groupby("region")["incidencia_pct"]
            .mean()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(10, 6))
        barras = plt.bar(promedios.index, promedios.values,
                         color="steelblue", edgecolor="black")

        plt.title("Incidencia de la Pobreza por Región (Personas, 1S 2026)",
                  fontsize=12, fontweight="bold")
        plt.xlabel("Región Geográfica", fontsize=10)
        plt.ylabel("Incidencia en Personas (%)", fontsize=10)
        plt.xticks(rotation=30, ha="right")
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        # Agregar etiquetas sobre cada barra
        for barra in barras:
            h = barra.get_height()
            plt.text(barra.get_x() + barra.get_width() / 2.0, h + 0.5,
                     f"{h:.1f}%", ha="center", va="bottom", fontsize=9)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Grafico guardado: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar gráfico de barras: {e}")
        print(f"\n[Error] Falló el gráfico de barras: {e}")
        return False


def graficar_histog_incidencia(
        df: pd.DataFrame,
        ruta_salida: str = "graficos/histog_incidencia.png") -> bool:
    """
    Genera un histograma de la incidencia de Pobreza en Personas.
    Usa solo las filas de nivel 'Aglomerado' (una por ciudad).
    """
    if df is None or df.empty:
        logging.error("Intento de generar histograma con dataset vacío.")
        print("\n[Error] Debe cargar el dataset antes de generar gráficos.")
        return False

    try:
        asegurar_carpeta_graficos()

        # Filtrar Pobreza en Personas, solo aglomerados (sin regiones/totales)
        df_filtrado = df[
            (df["indicador"] == "Pobreza")
            & (df["unidad"] == "Personas")
            & (df["nivel"] == "Aglomerado")
        ]

        serie_pct = df_filtrado["incidencia_pct"].dropna()

        plt.figure(figsize=(9, 5))
        plt.hist(serie_pct, bins=10, color="coral",
                 edgecolor="black", alpha=0.85)

        plt.title("Distribución de la Incidencia de Pobreza por Aglomerado "
                  "(Personas)", fontsize=12, fontweight="bold")
        plt.xlabel("Porcentaje de Pobreza (%)", fontsize=10)
        plt.ylabel("Cantidad de Aglomerados Urbanos", fontsize=10)
        plt.grid(axis="y", linestyle="--", alpha=0.7)

        plt.tight_layout()
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        logging.info(f"Grafico guardado: {ruta_salida}")
        return True

    except Exception as e:
        logging.error(f"Error al generar histograma: {e}")
        print(f"\n[Error] Ocurrió un fallo al generar el histograma: {e}")
        return False


if __name__ == "__main__":
    print("--- PRUEBAS DE GRAFICOS.PY ---")
    from analisis import cargar_dataset
    df_test = cargar_dataset()
    if df_test is not None:
        graficar_barras_region(df_test)
        graficar_histog_incidencia(df_test)
        print("[Éxito] Gráficos regenerados y guardados en 'graficos/'.")

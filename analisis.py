"""
analisis.py
Módulo propio para la carga, exploración, cálculo estadístico 
y filtrado de datos sobre Pobreza e Indigencia (INDEC 1S 2026).
"""

import logging
import os
import pandas as pd

# Configuración básica del registro de eventos y errores (logs)
logging.basicConfig(
    filename="analisis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def cargar_dataset(ruta_archivo: str = "data/pobreza_indec_1s2026_aglomerados.csv") -> pd.DataFrame | None:
    """Carga el dataset CSV de pobreza del INDEC en un DataFrame de pandas.

    Maneja excepciones en caso de que el archivo no exista o esté dañado.
    """
    try:
        if not os.path.exists(ruta_archivo):
            raise FileNotFoundError(f"No se encontró el archivo en la ruta: {ruta_archivo}")

        df = pd.read_csv(ruta_archivo)
        logging.info(f"Dataset cargado correctamente: {os.path.basename(ruta_archivo)} ({len(df)} filas)")
        return df

    except FileNotFoundError as e:
        logging.error(f"Error de lectura: {e}")
        print(f"\n[Error] {e}")
        return None
    except Exception as e:
        logging.error(f"Error inesperado al cargar el CSV: {e}")
        print("\n[Error] No se pudo leer el archivo CSV.")
        return None


def obtener_resumen_general(df: pd.DataFrame) -> dict | None:
    """Devuelve un diccionario con la estructura general del dataset (filas y columnas)."""
    if df is None or df.empty:
        logging.error("Intento de analizar un dataset no cargado o vacío.")
        print("\n[Error] Debe cargar el dataset antes de solicitar un resumen.")
        return None

    resumen = {
        "filas": len(df),
        "columnas": list(df.columns)
    }
    logging.info("Resumen general del dataset generado.")
    return resumen


def calcular_estadisticas_columna(df: pd.DataFrame, columna: str) -> dict | None:
    """Calcula estadísticas descriptivas (promedio, mínimo, máximo, mediana)

    para una columna numérica especificada.
    """
    if df is None or df.empty:
        logging.error("Intento de calcular estadísticas sin cargar el dataset.")
        print("\n[Error] Primero debe cargar el dataset.")
        return None

    try:
        if columna not in df.columns:
            raise KeyError(f"La columna '{columna}' no existe en el dataset.")

        serie_numerica = pd.to_numeric(df[columna], errors="coerce").dropna()

        if serie_numerica.empty:
            raise ValueError(f"La columna '{columna}' no contiene datos numéricos válidos.")

        stats = {
            "promedio": round(float(serie_numerica.mean()), 2),
            "minimo": round(float(serie_numerica.min()), 2),
            "maximo": round(float(serie_numerica.max()), 2),
            "mediana": round(float(serie_numerica.median()), 2)
        }
        logging.info(f"Estadísticas calculadas para la columna '{columna}'.")
        return stats

    except KeyError as e:
        logging.error(f"Columna inexistente solicitada: {columna}")
        print(f"\n[Error] {e}")
        return None
    except ValueError as e:
        logging.error(f"Columna no numérica solicitada: {columna}")
        print(f"\n[Error] {e}")
        return None
    except Exception as e:
        logging.error(f"Error al calcular estadísticas en '{columna}': {e}")
        print("\n[Error] Ocurrió un fallo al procesar la columna.")
        return None


if __name__ == "__main__":
    print("--- PRUEBAS INTERNAS DE ANALISIS.PY ---")
    df_prueba = cargar_dataset("data/pobreza_indec_1s2026_aglomerados.csv")

    if df_prueba is not None:
        print("Resumen general:", obtener_resumen_general(df_prueba))
        print("Stats de Incidencia (%):", calcular_estadisticas_columna(df_prueba, "incidencia_pct"))
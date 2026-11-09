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


def obtener_top_aglomerados(df: pd.DataFrame, indicador: str = "Pobreza", ascendente: bool = False, limite: int = 10) -> pd.DataFrame | None:
    """
    Retorna los N aglomerados con mayor o menor porcentaje de incidencia
    para un indicador específico (excluyendo filas de 'Total').
    
    - ascendente=False -> Los 10 peores (mayor porcentaje).
    - ascendente=True  -> Los 10 mejores (menor porcentaje).
    """
    if df is None or df.empty:
        logging.error("Intento de obtener ranking con dataset no cargado o vacío.")
        print("\n[Error] Debe cargar el dataset antes de obtener el ranking.")
        return None

    try:
        # Filtrar solo registros de personas y excluir filas de totales
        df_filtrado = df[
            (df["indicador"].str.lower() == indicador.lower()) & 
            (df["unidad"] == "Personas") & 
            (df["region"] != "Total") &
            (~df["area_geografica"].str.contains("Total", case=False, na=False))
        ]

        if df_filtrado.empty:
            logging.warning(f"No se encontraron datos para el indicador: {indicador}")
            print(f"\n[Aviso] No hay registros para el indicador '{indicador}'.")
            return None

        # Ordenar y seleccionar el Top N
        top_df = df_filtrado.sort_values(by="incidencia_pct", ascending=ascendente).head(limite)
        
        # Seleccionar columnas relevantes para la visualización
        columnas_visibles = ["area_geografica", "region", "indicador", "incidencia_pct"]
        resultado = top_df[columnas_visibles]
        
        tipo_ranking = "mejores (menor %)" if ascendente else "peores (mayor %)"
        logging.info(f"Ranking Top {limite} {tipo_ranking} generado para '{indicador}'.")
        return resultado

    except Exception as e:
        logging.error(f"Error al generar ranking de aglomerados: {e}")
        print("\n[Error] Ocurrió un fallo al procesar el ranking.")
        return None


def exportar_df_a_csv(df_filtrado: pd.DataFrame, ruta_salida: str) -> bool:
    """
    Exporta un DataFrame filtrado o un ranking procesado a un nuevo archivo CSV.
    """
    if df_filtrado is None or df_filtrado.empty:
        logging.error("Intento de exportar a CSV un DataFrame vacío o nulo.")
        print("\n[Error] No hay datos para exportar.")
        return False

    try:
        df_filtrado.to_csv(ruta_salida, index=False, encoding="utf-8")
        logging.info(f"Datos exportados correctamente a CSV en: {ruta_salida}")
        print(f"\n[Éxito] Archivo CSV exportado correctamente en: {ruta_salida}")
        return True
    except Exception as e:
        logging.error(f"Error al exportar a CSV: {e}")
        print(f"\n[Error] No se pudo guardar el archivo CSV: {e}")
        return False


if __name__ == "__main__":
    print("--- PRUEBAS INTERNAS DE ANALISIS.PY ---")
    df_prueba = cargar_dataset("data/pobreza_indec_1s2026_aglomerados.csv")

    if df_prueba is not None:
        print("\n1. Resumen general:")
        print(obtener_resumen_general(df_prueba))

        print("\n2. Stats de Incidencia (%):")
        print(calcular_estadisticas_columna(df_prueba, "incidencia_pct"))

        print("\n3. --- TOP 10 PEORES AGLOMERADOS (MAYOR POBREZA) ---")
        print(obtener_top_aglomerados(df_prueba, indicador="Pobreza", ascendente=False))

        print("\n4. --- TOP 10 MEJORES AGLOMERADOS (MENOR POBREZA) ---")
        print(obtener_top_aglomerados(df_prueba, indicador="Pobreza", ascendente=True))
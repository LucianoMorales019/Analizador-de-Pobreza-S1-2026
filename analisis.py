"""
analisis.py
Módulo propio para la carga, exploración, cálculo estadístico
y filtrado de datos sobre Pobreza e Indigencia (INDEC 1S 2026).
"""

import logging
import os
import pandas as pd

# La configuración del log (archivo, formato) se define una sola vez en
# main.py; este módulo solo registra eventos.

RUTA_DATASET = "data/pobreza_indec_1s2026_aglomerados.csv"


def cargar_dataset(ruta_archivo: str = RUTA_DATASET) -> pd.DataFrame | None:
    """Carga el dataset CSV de pobreza del INDEC en un DataFrame de pandas.

    Maneja excepciones en caso de que el archivo no exista o esté dañado.
    """
    try:
        if not os.path.exists(ruta_archivo):
            raise FileNotFoundError(
                f"No se encontró el archivo en la ruta: {ruta_archivo}"
            )

        df = pd.read_csv(ruta_archivo)
        logging.info(
            f"Dataset cargado: {os.path.basename(ruta_archivo)} "
            f"({len(df)} filas)"
        )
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
    """Devuelve un diccionario con la estructura general del dataset.

    Incluye cantidad de filas, nombres de columnas, tipo de dato de cada
    columna y cantidad de valores vacíos por columna.
    """
    if df is None or df.empty:
        logging.error("Intento de analizar un dataset no cargado o vacío.")
        print("\n[Error] Debe cargar el dataset antes de pedir un resumen.")
        return None

    resumen = {
        "filas": len(df),
        "columnas": list(df.columns),
        "tipos": {col: str(tipo) for col, tipo in df.dtypes.items()},
        "nulos": {col: int(n) for col, n in df.isnull().sum().items()}
    }
    logging.info("Resumen general del dataset generado.")
    return resumen


def calcular_estadisticas_columna(df: pd.DataFrame,
                                  columna: str) -> dict | None:
    """Calcula cantidad, promedio, mínimo, máximo y mediana de una columna.

    La columna debe existir y ser numérica; si no, informa el error.
    """
    if df is None or df.empty:
        logging.error("Intento de calcular estadísticas sin dataset.")
        print("\n[Error] Primero debe cargar el dataset.")
        return None

    try:
        if columna not in df.columns:
            raise KeyError(f"La columna '{columna}' no existe en el dataset.")

        serie_numerica = pd.to_numeric(df[columna], errors="coerce").dropna()

        if serie_numerica.empty:
            raise ValueError(
                f"La columna '{columna}' no tiene datos numéricos válidos."
            )

        stats = {
            "cantidad": int(serie_numerica.count()),
            "promedio": round(float(serie_numerica.mean()), 2),
            "minimo": round(float(serie_numerica.min()), 2),
            "maximo": round(float(serie_numerica.max()), 2),
            "mediana": round(float(serie_numerica.median()), 2)
        }
        logging.info(f"Estadísticas calculadas para la columna '{columna}'.")
        return stats

    except KeyError as e:
        logging.error(f"Columna inexistente: {columna}")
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


def filtrar_datos(df: pd.DataFrame, columna: str,
                  valor: str) -> pd.DataFrame | None:
    """Devuelve las filas donde la columna elegida coincide con el valor.

    La comparación no distingue mayúsculas de minúsculas.
    """
    if df is None or df.empty:
        logging.error("Intento de filtrar sin cargar el dataset.")
        print("\n[Error] Primero debe cargar el dataset.")
        return None

    if columna not in df.columns:
        logging.error(f"Columna inexistente: {columna}")
        print(f"\n[Error] La columna '{columna}' no existe en el dataset.")
        return None

    coincide = df[columna].astype(str).str.lower() == valor.lower()
    df_filtrado = df[coincide]
    logging.info(
        f"Filtro aplicado: {columna} = '{valor}' ({len(df_filtrado)} filas)"
    )
    return df_filtrado


def obtener_top_aglomerados(df: pd.DataFrame, indicador: str = "Pobreza",
                            ascendente: bool = False,
                            limite: int = 10) -> pd.DataFrame | None:
    """
    Retorna los N aglomerados con mayor o menor porcentaje de incidencia
    para un indicador específico (solo filas de nivel 'Aglomerado').

    - ascendente=False -> Los 10 peores (mayor porcentaje).
    - ascendente=True  -> Los 10 mejores (menor porcentaje).
    """
    if df is None or df.empty:
        logging.error("Intento de obtener ranking con dataset no cargado.")
        print("\n[Error] Debe cargar el dataset antes de obtener el ranking.")
        return None

    try:
        # Solo personas y solo aglomerados: se excluyen las filas de
        # regiones y totales, que son agregados y no ciudades.
        df_filtrado = df[
            (df["indicador"].str.lower() == indicador.lower())
            & (df["unidad"] == "Personas")
            & (df["nivel"] == "Aglomerado")
        ]

        if df_filtrado.empty:
            logging.warning(
                f"No se encontraron datos para el indicador: {indicador}"
            )
            print(f"\n[Aviso] No hay registros para '{indicador}'.")
            return None

        # Ordenar y seleccionar el Top N
        top_df = df_filtrado.sort_values(
            by="incidencia_pct", ascending=ascendente
        ).head(limite)

        # Seleccionar columnas relevantes para la visualización
        columnas_visibles = [
            "area_geografica", "region", "indicador", "incidencia_pct"
        ]
        resultado = top_df[columnas_visibles]

        tipo_ranking = ("mejores (menor %)" if ascendente
                        else "peores (mayor %)")
        logging.info(
            f"Ranking Top {limite} {tipo_ranking} generado para '{indicador}'."
        )
        return resultado

    except Exception as e:
        logging.error(f"Error al generar ranking de aglomerados: {e}")
        print("\n[Error] Ocurrió un fallo al procesar el ranking.")
        return None


def exportar_df_a_csv(df_filtrado: pd.DataFrame, ruta_salida: str) -> bool:
    """
    Exporta un DataFrame filtrado o un ranking a un nuevo archivo CSV.
    """
    if df_filtrado is None or df_filtrado.empty:
        logging.error("Intento de exportar a CSV un DataFrame vacío o nulo.")
        print("\n[Error] No hay datos para exportar.")
        return False

    try:
        df_filtrado.to_csv(ruta_salida, index=False, encoding="utf-8")
        logging.info(f"Datos exportados correctamente a CSV en: {ruta_salida}")
        print(f"\n[Éxito] Archivo CSV exportado en: {ruta_salida}")
        return True
    except Exception as e:
        logging.error(f"Error al exportar a CSV: {e}")
        print(f"\n[Error] No se pudo guardar el archivo CSV: {e}")
        return False


if __name__ == "__main__":
    print("--- PRUEBAS INTERNAS DE ANALISIS.PY ---")
    df_prueba = cargar_dataset()

    if df_prueba is not None:
        print("\n1. Resumen general:")
        print(obtener_resumen_general(df_prueba))

        print("\n2. Stats de Incidencia (%):")
        print(calcular_estadisticas_columna(df_prueba, "incidencia_pct"))

        print("\n3. Filtro region = Noreste:")
        print(filtrar_datos(df_prueba, "region", "Noreste"))

        print("\n4. --- TOP 10 PEORES AGLOMERADOS (MAYOR POBREZA) ---")
        print(obtener_top_aglomerados(df_prueba, ascendente=False))

        print("\n5. --- TOP 10 MEJORES AGLOMERADOS (MENOR POBREZA) ---")
        print(obtener_top_aglomerados(df_prueba, ascendente=True))

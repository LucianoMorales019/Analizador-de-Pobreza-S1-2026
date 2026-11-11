"""
main.py
Script principal de ejecucion interactiva por consola.
Analizador de Pobreza e Indigencia en Argentina (INDEC 1S 2026).
"""

import json
import logging
import os
import sys
import pandas as pd
from tabulate import tabulate

from analisis import (
    RUTA_DATASET,
    cargar_dataset,
    obtener_resumen_general,
    calcular_estadisticas_columna,
    filtrar_datos,
    obtener_top_aglomerados,
    exportar_df_a_csv
)
from graficos import graficar_barras_region, graficar_histog_incidencia

# Configuración única del registro de eventos para todo el programa
logging.basicConfig(
    filename="analisis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

RUTA_BARRAS = "graficos/barras_region.png"
RUTA_HISTOGRAMA = "graficos/histog_incidencia.png"
MSJ_SIN_DATASET = "\n[Error] Primero debe cargar el dataset (Opción 1)."


def mostrar_menu_principal() -> None:
    """Muestra el menú interactivo principal por consola."""
    print("\n=======================================================")
    print("  ANALIZADOR DE POBREZA E INDIGENCIA (INDEC 1S 2026)")
    print("=======================================================")
    print("1. Cargar dataset")
    print("2. Ver información general")
    print("3. Calcular estadísticas de una columna")
    print("4. Filtrar datos")
    print("5. Generar y guardar gráficos PNG")
    print("6. Salir y guardar resumen en JSON")
    print("7. Ranking Top 10 Aglomerados y Exportación CSV (Mejora)")
    print("=======================================================")


def mostrar_info_general(df: pd.DataFrame) -> None:
    """Muestra primeras filas, tipos de columnas y valores vacíos."""
    resumen = obtener_resumen_general(df)
    if resumen is None:
        return

    print(f"\n--- INFORMACIÓN GENERAL ({resumen['filas']} filas, "
          f"{len(resumen['columnas'])} columnas) ---")
    # Vista previa con las columnas principales: las 9 juntas no entran
    # en el ancho de la terminal y la tabla se desarma.
    vista_previa = ["area_geografica", "nivel", "indicador",
                    "unidad", "incidencia_pct"]
    print("\nPrimeras 5 filas (columnas principales):")
    print(tabulate(df[vista_previa].head(), headers="keys",
                   tablefmt="fancy_grid", showindex=False))

    tabla_columnas = [
        [col, resumen["tipos"][col], resumen["nulos"][col]]
        for col in resumen["columnas"]
    ]
    print("\nColumnas, tipos y valores vacíos:")
    print(tabulate(tabla_columnas,
                   headers=["Columna", "Tipo", "Valores vacíos"],
                   tablefmt="fancy_grid"))


def opcion_filtrar(df: pd.DataFrame) -> None:
    """Pide una columna de categorías y un valor, y muestra coincidencias."""
    if df is None:
        print(MSJ_SIN_DATASET)
        return

    categoricas = list(df.select_dtypes(exclude="number").columns)
    print(f"\nColumnas de categorías: {categoricas}")
    col = input("Ingrese la columna para filtrar: ").strip()
    if col in df.columns:
        valores = sorted(df[col].astype(str).unique())
        print(f"Valores posibles: {valores}")
    valor = input("Ingrese el valor a buscar: ").strip()

    df_filtrado = filtrar_datos(df, col, valor)
    if df_filtrado is None:
        return

    print(f"\n[Resultado] Se encontraron {len(df_filtrado)} registros "
          f"para {col} = '{valor}'.")
    if not df_filtrado.empty:
        columnas = ["area_geografica", "region", "indicador",
                    "unidad", "incidencia_pct"]
        print("Mostrando las primeras 10 filas:")
        print(tabulate(df_filtrado[columnas].head(10), headers="keys",
                       tablefmt="fancy_grid", showindex=False))


def submenu_ranking(df: pd.DataFrame) -> None:
    """Despliega el submenú de ranking y exportación a CSV."""
    if df is None or df.empty:
        print(MSJ_SIN_DATASET)
        return

    print("\n--- SUBMENÚ: RANKING Y EXPORTACIÓN ---")
    print("1. Ver 10 peores aglomerados (Mayor Pobreza)")
    print("2. Ver 10 mejores aglomerados (Menor Pobreza)")
    print("3. Volver al menú principal")

    op = input("\nIngrese una sub-opción (1-3): ").strip()

    if op == "1":
        top = obtener_top_aglomerados(df, indicador="Pobreza",
                                      ascendente=False, limite=10)
        if top is not None:
            print("\n--- TOP 10 PEORES AGLOMERADOS (MAYOR POBREZA %) ---")
            print(tabulate(top, headers="keys", tablefmt="fancy_grid",
                           showindex=False))
            exp = input("\n¿Desea exportar este ranking a CSV? (s/n): ")
            if exp.strip().lower() == "s":
                exportar_df_a_csv(top, "data/top10_peores_pobreza.csv")

    elif op == "2":
        top = obtener_top_aglomerados(df, indicador="Pobreza",
                                      ascendente=True, limite=10)
        if top is not None:
            print("\n--- TOP 10 MEJORES AGLOMERADOS (MENOR POBREZA %) ---")
            print(tabulate(top, headers="keys", tablefmt="fancy_grid",
                           showindex=False))
            exp = input("\n¿Desea exportar este ranking a CSV? (s/n): ")
            if exp.strip().lower() == "s":
                exportar_df_a_csv(top, "data/top10_mejores_pobreza.csv")

    elif op == "3":
        print("\nRegresando al menú principal...")
    else:
        print("\n[Error] Sub-opción no válida.")


def main() -> None:
    """Ejecuta el menú principal hasta que el usuario elige Salir.

    Va guardando en un diccionario los resultados de la sesión, que se
    escriben en resumen.json al salir.
    """
    df: pd.DataFrame | None = None
    resumen_sesion: dict = {
        "dataset": None,
        "filas": 0,
        "columnas": [],
        "estadisticas": {},
        "graficos_generados": []
    }

    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción (1-7): ").strip()

        if opcion == "1":
            df = cargar_dataset(RUTA_DATASET)
            if df is not None:
                print(f"\n[Éxito] Dataset cargado desde '{RUTA_DATASET}': "
                      f"{len(df)} filas y {len(df.columns)} columnas.")
                resumen_sesion["dataset"] = os.path.basename(RUTA_DATASET)
                resumen_sesion["filas"] = len(df)
                resumen_sesion["columnas"] = list(df.columns)

        elif opcion == "2":
            mostrar_info_general(df)

        elif opcion == "3":
            if df is None:
                print(MSJ_SIN_DATASET)
                continue

            numericas = list(df.select_dtypes(include="number").columns)
            print(f"\nColumnas numéricas disponibles: {numericas}")
            col = input("Ingrese el nombre de la columna a analizar: ").strip()
            stats = calcular_estadisticas_columna(df, col)
            if stats is not None:
                print(f"\n--- ESTADÍSTICAS DE '{col}' ---")
                tabla_stats = [[k.capitalize(), v] for k, v in stats.items()]
                print(tabulate(tabla_stats, headers=["Estadística", "Valor"],
                               tablefmt="fancy_grid"))
                resumen_sesion["estadisticas"][col] = stats

        elif opcion == "4":
            opcion_filtrar(df)

        elif opcion == "5":
            if df is None:
                print(MSJ_SIN_DATASET)
                continue

            print("\nGenerando visualizaciones...")
            ok_barras = graficar_barras_region(df, RUTA_BARRAS)
            ok_hist = graficar_histog_incidencia(df, RUTA_HISTOGRAMA)
            for ok, ruta in ((ok_barras, RUTA_BARRAS),
                             (ok_hist, RUTA_HISTOGRAMA)):
                if ok and ruta not in resumen_sesion["graficos_generados"]:
                    resumen_sesion["graficos_generados"].append(ruta)
            if ok_barras and ok_hist:
                print("[Éxito] Gráficos guardados en 'graficos/'.")

        elif opcion == "6":
            print("\nFinalizando la sesión...")
            try:
                with open("resumen.json", "w", encoding="utf-8") as f:
                    json.dump(resumen_sesion, f, indent=4, ensure_ascii=False)
                print("[Éxito] Resumen exportado a 'resumen.json'. "
                      "¡Hasta luego!")
            except Exception as e:
                logging.error(f"No se pudo guardar resumen.json: {e}")
                print(f"[Error] No se pudo guardar resumen.json: {e}")
            logging.info("Programa finalizado por el usuario.")
            sys.exit(0)

        elif opcion == "7":
            submenu_ranking(df)

        else:
            logging.warning(f"Opción de menú inválida: {opcion}")
            print("\n[Error] Opción no válida. Elija del 1 al 7.")


if __name__ == "__main__":
    main()

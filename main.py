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
    cargar_dataset,
    obtener_resumen_general,
    calcular_estadisticas_columna,
    obtener_top_aglomerados,
    exportar_df_a_csv
)
from graficos import graficar_barras_region, graficar_histog_incidencia

logging.basicConfig(
    filename="analisis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def mostrar_menu_principal() -> None:
    """Muestra el menú interactivo principal por consola."""
    print("\n=======================================================")
    print("  ANALIZADOR DE POBREZA E INDIGENCIA (INDEC 1S 2026)")
    print("=======================================================")
    print("1. Cargar dataset")
    print("2. Ver resumen general (filas y columnas)")
    print("3. Calcular estadísticas de una columna")
    print("4. Filtrar datos por indicador")
    print("5. Generar y guardar gráficos PNG")
    print("6. Salir y guardar resumen en JSON")
    print("7. Ranking Top 10 Aglomerados y Exportación CSV (Mejora)")
    print("=======================================================")


def submenú_ranking(df: pd.DataFrame) -> None:
    """Despliega el submenú de ranking y exportación a CSV."""
    if df is None or df.empty:
        print("\n[Error] Primero debe cargar el dataset (Opción 1).")
        return

    print("\n--- SUBMENÚ: RANKING Y EXPORTACIÓN ---")
    print("1. Ver 10 peores aglomerados (Mayor Pobreza)")
    print("2. Ver 10 mejores aglomerados (Menor Pobreza)")
    print("3. Volver al menú principal")
    
    op = input("\nIngrese una sub-opción (1-3): ").strip()

    if op == "1":
        top = obtener_top_aglomerados(df, indicador="Pobreza", ascendente=False, limite=10)
        if top is not None:
            print("\n--- TOP 10 PEORES AGLOMERADOS (MAYOR POBREZA %) ---")
            print(tabulate(top, headers="keys", tablefmt="fancy_grid", showindex=False))
            exp = input("\n¿Desea exportar este ranking a CSV? (s/n): ").strip().lower()
            if exp == "s":
                exportar_df_a_csv(top, "data/top10_peores_pobreza.csv")

    elif op == "2":
        top = obtener_top_aglomerados(df, indicador="Pobreza", ascendente=True, limite=10)
        if top is not None:
            print("\n--- TOP 10 MEJORES AGLOMERADOS (MENOR POBREZA %) ---")
            print(tabulate(top, headers="keys", tablefmt="fancy_grid", showindex=False))
            exp = input("\n¿Desea exportar este ranking a CSV? (s/n): ").strip().lower()
            if exp == "s":
                exportar_df_a_csv(top, "data/top10_mejores_pobreza.csv")

    elif op == "3":
        print("\nRegresando al menú principal...")
    else:
        print("\n[Error] Sub-opción no válida.")


def main() -> None:
    df: pd.DataFrame | None = None
    resumen_sesion: dict = {}

    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción (1-7): ").strip()

        if opcion == "1":
            ruta = "data/pobreza_indec_1s2026_aglomerados.csv"
            df = cargar_dataset(ruta)
            if df is not None:
                print(f"\n[Éxito] Dataset cargado correctamente desde '{ruta}'.")
                resumen_sesion["dataset_cargado"] = True
                resumen_sesion["total_filas"] = len(df)

        elif opcion == "2":
            resumen = obtener_resumen_general(df)
            if resumen is not None:
                print("\n--- RESUMEN GENERAL ---")
                tabla_resumen = [
                    ["Total de Filas", resumen["filas"]],
                    ["Total de Columnas", len(resumen["columnas"])],
                    ["Columnas", ", ".join(resumen["columnas"])]
                ]
                print(tabulate(tabla_resumen, headers=["Métrica", "Detalle"], tablefmt="fancy_grid"))

        elif opcion == "3":
            if df is None:
                print("\n[Error] Primero debe cargar el dataset (Opción 1).")
                continue
            
            print(f"\nColumnas disponibles: {list(df.columns)}")
            col = input("Ingrese el nombre de la columna a analizar: ").strip()
            stats = calcular_estadisticas_columna(df, col)
            if stats is not None:
                print(f"\n--- ESTADÍSTICAS DE '{col}' ---")
                tabla_stats = [[k.capitalize(), v] for k, v in stats.items()]
                print(tabulate(tabla_stats, headers=["Estadística", "Valor"], tablefmt="fancy_grid"))
                resumen_sesion[f"stats_{col}"] = stats

        elif opcion == "4":
            if df is None:
                print("\n[Error] Primero debe cargar el dataset (Opción 1).")
                continue
            
            ind = input("Ingrese el indicador a filtrar (ej: Pobreza / Indigencia): ").strip()
            df_filtrado = df[df["indicador"].str.lower() == ind.lower()]
            print(f"\n[Resultado] Se encontraron {len(df_filtrado)} registros para '{ind}'.")
            if not df_filtrado.empty:
                muestra = df_filtrado[["area_geografica", "region", "unidad", "incidencia_pct"]].head(10)
                print(tabulate(muestra, headers="keys", tablefmt="fancy_grid", showindex=False))

        elif opcion == "5":
            if df is None:
                print("\n[Error] Primero debe cargar el dataset (Opción 1).")
                continue

            print("\nGenerando visualizaciones...")
            ok_barras = graficar_barras_region(df)
            ok_hist = graficar_histog_incidencia(df)
            if ok_barras and ok_hist:
                print("[Éxito] Gráficos guardados correctamente en la carpeta 'graficos/'.")

        elif opcion == "6":
            print("\nFinalizando la sesión...")
            try:
                with open("resumen.json", "w", encoding="utf-8") as f:
                    json.dump(resumen_sesion, f, indent=4, ensure_ascii=False)
                print("[Éxito] Resumen exportado a 'resumen.json'. ¡Hasta luego!")
            except Exception as e:
                print(f"[Error] No se pudo guardar resumen.json: {e}")
            logging.info("Programa finalizado por el usuario.")
            sys.exit(0)

        elif opcion == "7":
            submenú_ranking(df)

        else:
            print("\n[Error] Opción no válida. Ingrese un número entre 1 y 7.")


if __name__ == "__main__":
    main()
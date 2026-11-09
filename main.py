"""
main.py
Módulo principal que controla la ejecución interactiva por consola.
Analizador de Datos de Pobreza e Indigencia (INDEC 1S 2026).
"""

import json
import logging
import sys

from analisis import (
    calcular_estadisticas_columna,
    cargar_dataset,
    obtener_resumen_general,
)
from graficos import (
    graficar_barras_region,
    graficar_histog_incidencia,
)


def mostrar_menu() -> None:
    """Muestra en la consola el menú de opciones del programa."""
    print("\n" + "=" * 50)
    print("      ANALIZADOR DE DATOS DE POBREZA (INDEC)")
    print("=" * 50)
    print("1. Cargar dataset")
    print("2. Ver resumen general (filas y columnas)")
    print("3. Calcular estadísticas de una columna")
    print("4. Filtrar datos por región o indicador")
    print("5. Generar y guardar gráficos PNG")
    print("6. Salir y guardar resumen en JSON")
    print("=" * 50)


def main() -> None:
    """Función principal que coordina el flujo interactivo del menú."""
    df = None
    ruta_csv = "data/pobreza_indec_1s2026_aglomerados.csv"
    resumen_sesion = {}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            print(f"\nCargando dataset desde {ruta_csv}...")
            df = cargar_dataset(ruta_csv)
            if df is not None:
                print(f"[Éxito] Dataset cargado con {len(df)} filas y {len(df.columns)} columnas.")

        elif opcion == "2":
            if df is None:
                print("\n[Aviso] Primero debe cargar el dataset (Opción 1).")
            else:
                info = obtener_resumen_general(df)
                if info:
                    print(f"\n--- RESUMEN DEL DATASET ---")
                    print(f"Total de registros (filas): {info['filas']}")
                    print(f"Columnas disponibles: {', '.join(info['columnas'])}")

        elif opcion == "3":
            if df is None:
                print("\n[Aviso] Primero debe cargar el dataset (Opción 1).")
            else:
                col = input("Ingrese el nombre de la columna numérica (ej: incidencia_pct, total_miles): ").strip()
                stats = calcular_estadisticas_columna(df, col)
                if stats:
                    print(f"\n--- ESTADÍSTICAS EN '{col}' ---")
                    print(f"Promedio: {stats['promedio']}")
                    print(f"Mínimo:   {stats['minimo']}")
                    print(f"Máximo:   {stats['maximo']}")
                    print(f"Mediana:  {stats['mediana']}")
                    resumen_sesion[f"stats_{col}"] = stats

        elif opcion == "4":
            if df is None:
                print("\n[Aviso] Primero debe cargar el dataset (Opción 1).")
            else:
                indicador = input("Ingrese el indicador a filtrar (Pobreza / Indigencia): ").strip().capitalize()
                filtrado = df[df["indicador"] == indicador]
                print(f"\n[Resultado] Se encontraron {len(filtrado)} registros para el indicador '{indicador}'.")

        elif opcion == "5":
            if df is None:
                print("\n[Aviso] Primero debe cargar el dataset (Opción 1).")
            else:
                print("\nGenerando gráficos...")
                graficar_barras_region(df)
                graficar_histog_incidencia(df)
                print("[Éxito] Gráficos guardados en la carpeta 'graficos/'.")

        elif opcion == "6":
            print("\nFinalizando programa...")
            if df is not None:
                resumen_sesion["total_filas"] = len(df)
                resumen_sesion["columnas"] = list(df.columns)
            
            # Guardado automático de resumen.json
            try:
                with open("resumen.json", "w", encoding="utf-8") as file:
                    json.dump(resumen_sesion, file, indent=4, ensure_ascii=False)
                logging.info("Resumen de sesión exportado exitosamente a resumen.json.")
                print("[Éxito] Archivo 'resumen.json' generado correctamente.")
            except Exception as e:
                logging.error(f"Error al escribir resumen.json: {e}")
                print(f"[Error] No se pudo guardar resumen.json: {e}")

            print("¡Hasta luego!")
            sys.exit(0)

        else:
            print("\n[Opción inválida] Ingrese un número del 1 al 6.")



if __name__ == "__main__":
    main()
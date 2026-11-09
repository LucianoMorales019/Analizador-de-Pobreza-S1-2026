# 📊 Analizador de Datos de Pobreza e Indigencia en Argentina (INDEC 1S 2026)

Este proyecto es una aplicación interactiva por consola desarrollada en Python que permite explorar, analizar estadísticamente, filtrar y visualizar los datos oficiales del INDEC sobre la incidencia de la pobreza y la indigencia en los aglomerados urbanos de Argentina correspondientes al primer semestre de 2026.

El desarrollo fue realizado para la materia **Programación 1** (ISTEA) y cumple con las buenas prácticas de diseño modular (PEP 8), uso de entornos virtuales, manejo defensivo de excepciones, registro de eventos (`logging`) y **mejoras opcionales de presentación y análisis**.

---

## 👥 Integrantes

* **Luciano Oscar Morales** 

---

## 🛠️ Requisitos Previos e Instalación

### 1. Requisitos
* **Python:** Versión 3.10 o superior.
* **Entorno Virtual:** Creado con el módulo nativo `venv`.

### 2. Pasos de Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/LucianoMorales019/Parcial2.git
   cd Parcial2
   ```

2. **Crear y activar el entorno virtual (`.venv`):**
   * **En Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```
   * **En Linux / macOS:**
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```

3. **Instalar dependencias congeladas:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Ejecución del Programa

Con el entorno virtual activo `(.venv)`, ejecutá el punto de entrada principal del programa:

```bash
python main.py
```

### 📋 Menú Interactivo (Opciones 1 a 7)

El sistema desplegará una interfaz de consola con las siguientes opciones:

1. **Cargar dataset:**  
   Lee el archivo CSV oficial ubicado en la ruta `data/pobreza_indec_1s2026_aglomerados.csv` empleando la librería `pandas`. Registra la lectura en `analisis.log`.
2. **Ver resumen general (filas y columnas):**  
   Muestra el total de registros (168 filas) y el listado de nombres de columnas presentes en el dataset, presentado en formato de tabla con bordes.
3. **Calcular estadísticas de una columna:**  
   Solicita el nombre de una columna numérica (ej: `incidencia_pct` o `total_miles`) y calcula automáticamente su promedio, valor mínimo, valor máximo y mediana.
4. **Filtrar datos por indicador:**  
   Permite filtrar la información por un indicador específico (ej: `Pobreza` o `Indigencia`) y contabiliza los registros coincidentes, desplegando una muestra de resultados en tabla.
5. **Generar y guardar gráficos PNG:**  
   Invoca el módulo `graficos.py` para construir y almacenar dos gráficos estandarizados en la carpeta `graficos/` (`barras_region.png` e `histog_incidencia.png`).
6. **Salir y guardar resumen en JSON:**  
   Exporta las estadísticas y métricas acumuladas durante la sesión al archivo `resumen.json`, registra la salida en el archivo de logs y finaliza la ejecución de forma limpia.
7. **Ranking Top 10 Aglomerados y Exportación CSV (Mejora Opcional):**  
   Despliega un submenú interactivo para explorar el ranking de los 10 aglomerados con mayor o menor tasa de pobreza y ofrece la opción de exportar el resultado a un nuevo archivo CSV.

---

## ⭐ Mejoras Opcionales Implementadas

Para enriquecer la versión básica del parcial y llevar la experiencia a un estándar profesional, se incorporaron dos mejoras adicionales:

### 1. Formato de Tablas en Consola (`tabulate`)
* **Qué hace:** Reemplaza la impresión de texto plano en consola por tablas formateadas con bordes estilizados (`fancy_grid`).
* **Implementación:** Se integró la librería de terceros `tabulate` en `main.py` para renderizar visualmente el resumen general, las estadísticas descriptivas, las muestras filtradas y las tablas del ranking Top 10.

### 2. Submenú de Ranking (Top 10) y Exportación a CSV
* **Qué hace:** En la **Opción 7** del menú principal se incorporó un submenú que permite al usuario:
  * Consultar los **10 aglomerados urbanos con mayor porcentaje de pobreza** (los 10 peores).
  * Consultar los **10 aglomerados urbanos con menor porcentaje de pobreza** (los 10 mejores).
  * **Exportar a CSV:** Permite guardar la tabla consultada en la carpeta `data/` como un archivo `.csv` independiente (ej: `top10_peores_pobreza.csv` o `top10_mejores_pobreza.csv`).
* **Implementación:** Se crearon las funciones `obtener_top_aglomerados()` y `exportar_df_a_csv()` dentro de `analisis.py` de forma modular sin alterar el código preexistente.

---

## 📝 Registro de Eventos y Auditoría (`analisis.log`)

El sistema incluye una auditoría en tiempo real implementada mediante el módulo nativo `logging`. Cada acción relevante (carga de dataset, cálculo de estadísticas, generación de gráficos, rankings o captura de errores) se graba automáticamente en el archivo `analisis.log` con el siguiente formato estandarizado:

```text
2026-11-09 13:43:00 | INFO | Dataset cargado correctamente: pobreza_indec_1s2026_aglomerados.csv (168 filas)
2026-11-09 13:43:15 | INFO | Estadísticas calculadas para la columna 'incidencia_pct'.
2026-11-09 13:43:30 | INFO | Gráfico de barras corregido guardado en: graficos/barras_region.png
2026-11-09 13:43:45 | INFO | Ranking Top 10 peores (mayor %) generado para 'Pobreza'.
2026-11-09 13:43:50 | INFO | Datos exportados correctamente a CSV en: data/top10_peores_pobreza.csv
```

---

## 📂 Descripción del Dataset

* **Tema:** Pobreza e Indigencia por Aglomerados Urbanos y Regiones en Argentina.
* **Fuente:** Instituto Nacional de Estadística y Censos (INDEC) / Portal Oficial Datos Argentina.
* **Ubicación:** `data/pobreza_indec_1s2026_aglomerados.csv` (168 filas).

### Columnas principales:
* `periodo` *(texto)*: Período del informe (ej: "1S 2026").
* `region` *(categoría)*: Región geográfica ("Noreste", "Cuyo", "Noroeste", "Pampeana", "Patagonia", "Gran Buenos Aires").
* `area_geografica` *(categoría)*: Nombre del aglomerado urbano específico o total regional.
* `indicador` *(categoría)*: Indicador evaluado ("Pobreza" o "Indigencia").
* `unidad` *(categoría)*: Unidad de análisis ("Hogares" o "Personas").
* `total_miles` *(numérica)*: Total de población o viviendas expresado en miles.
* `incidencia_pct` *(numérica)*: Porcentaje de incidencia del indicador.

---

## 📈 Gráficos Generados

Las visualizaciones se exportan a la carpeta `graficos/`:

1. **`graficos/barras_region.png`:** Comparativa del porcentaje promedio de pobreza por región geográfica (excluye totales agregados para evitar doble contabilización).
2. **`graficos/histog_incidencia.png`:** Histograma de frecuencias que representa la distribución del porcentaje de pobreza en personas a través de los aglomerados urbanos del país.

---

## 🔍 Conclusiones del Análisis de Datos

1. **Disparidad Regional:** La región del Noreste (NEA) presenta la mayor incidencia promedio de pobreza en personas (superando el 40%), en comparación con regiones de menor incidencia promedio como el Gran Buenos Aires (26.7%) o la Patagonia (29.3%).
2. **Distribución en Aglomerados:** La mayor concentración de aglomerados urbanos en el país registra una tasa de pobreza de personas agrupada principalmente en el intervalo del 33% al 38%.
3. **Brecha Indigencia vs. Pobreza:** El análisis muestra que las tasas de indigencia en personas se mantienen en torno a valores de un solo dígito (promedio cercano al 7.5%), actuando como el núcleo de extrema vulnerabilidad dentro de la tasa general de pobreza urbana.

---

## 📁 Estructura del Proyecto

```text
Parcial2/
├── .venv/               # Entorno virtual aislado (excluido en .gitignore)
├── .gitignore           # Archivo de exclusión para Git (.venv/, __pycache__/, etc.)
├── README.md            # Documentación completa y conclusiones del proyecto
├── requirements.txt     # Dependencias congeladas (pandas, matplotlib, tabulate)
├── main.py              # Script principal con menú interactivo por consola y tablas
├── analisis.py          # Módulo propio para lectura, estadísticas, rankings y exportación CSV
├── graficos.py          # Módulo propio para generación de gráficos PNG
├── resumen.json         # Resultado exportado al salir del programa
├── analisis.log         # Archivo de registro de eventos y errores (logging)
├── data/
│   ├── pobreza_indec_1s2026_aglomerados.csv  # Dataset oficial en formato CSV
│   └── top10_peores_pobreza.csv              # Exportación CSV generada por el usuario
└── graficos/            # Carpeta con las imágenes PNG generadas por el programa
```

---

*Desarrollado para la materia Programación 1 - ISTEA.*
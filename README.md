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
2. **Ver información general:**  
   Muestra las primeras 5 filas, el nombre y tipo de dato de cada columna y la cantidad de valores vacíos por columna.
3. **Calcular estadísticas de una columna:**  
   Solicita el nombre de una columna numérica (ej: `incidencia_pct` o `total_miles`) y calcula su cantidad de valores, promedio, mínimo, máximo y mediana.
4. **Filtrar datos:**  
   El usuario elige una columna de categorías (ej: `region`, `indicador`, `unidad`) y un valor (ej: `Noreste`). Se muestran las filas que coinciden y cuántas son. Cada filtro queda registrado en `analisis.log`.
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
2026-11-11 18:13:15 | INFO | Dataset cargado: pobreza_indec_1s2026_aglomerados.csv (168 filas)
2026-11-11 18:13:16 | INFO | Estadísticas calculadas para la columna 'incidencia_pct'.
2026-11-11 18:13:16 | INFO | Filtro aplicado: region = 'noreste' (20 filas)
2026-11-11 18:13:16 | INFO | Grafico guardado: graficos/barras_region.png
2026-11-11 18:13:16 | ERROR | Columna inexistente: precioo
2026-11-09 13:43:45 | INFO | Ranking Top 10 peores (mayor %) generado para 'Pobreza'.
2026-11-09 13:43:50 | INFO | Datos exportados correctamente a CSV en: data/top10_peores_pobreza.csv
```

---

## 📂 Descripción del Dataset

* **Tema:** Pobreza e Indigencia por Aglomerados Urbanos y Regiones en Argentina.
* **Fuente:** Instituto Nacional de Estadística y Censos (INDEC), informe técnico [*Incidencia de la pobreza y la indigencia en 31 aglomerados urbanos. Primer semestre de 2026*](https://www.indec.gob.ar/uploads/informesdeprensa/eph_pobreza_09_2670733F4C4D.pdf) (cuadros 4.1 y 4.2), publicado el 24/09/2026. El CSV se armó a partir de esas tablas sin modificar los valores.
* **Ubicación:** `data/pobreza_indec_1s2026_aglomerados.csv` (168 filas).

### Columnas principales:
* `periodo` *(texto)*: Período del informe (ej: "1S 2026").
* `region` *(categoría)*: Región geográfica ("Noreste", "Cuyo", "Noroeste", "Pampeana", "Patagonia", "Gran Buenos Aires").
* `area_geografica` *(categoría)*: Nombre del aglomerado urbano, de la región o del total.
* `nivel` *(categoría)*: Nivel de agregación de la fila ("Aglomerado", "Región" o "Total").
* `indicador` *(categoría)*: Indicador evaluado ("Pobreza" o "Indigencia").
* `unidad` *(categoría)*: Unidad de análisis ("Hogares" o "Personas").
* `total_miles` *(numérica)*: Total de población o viviendas expresado en miles.
* `incidencia_pct` *(numérica)*: Porcentaje de incidencia del indicador.
* `coef_variacion_pct` *(numérica)*: Coeficiente de variación de la estimación (error de muestreo relativo).

---

## 📈 Gráficos Generados

Las visualizaciones se exportan a la carpeta `graficos/`:

1. **`graficos/barras_region.png`:** Porcentaje de personas pobres en cada una de las 6 regiones (usa las filas de nivel "Región", que traen el dato oficial de cada región).

![Pobreza por región](graficos/barras_region.png)

2. **`graficos/histog_incidencia.png`:** Histograma con la distribución del porcentaje de pobreza en personas en los 32 aglomerados (filas de nivel "Aglomerado").

![Distribución de la pobreza por aglomerado](graficos/histog_incidencia.png)

---

## 🔍 Conclusiones del Análisis de Datos

1. **Disparidad Regional:** El Noreste (NEA) es la región con mayor pobreza en personas (41,5%), seguida por Cuyo (36,7%). La Patagonia es la de menor incidencia (28,4%), y el Gran Buenos Aires queda en el medio (32,1%).
2. **Distribución en Aglomerados:** 19 de los 32 aglomerados tienen entre 29% y 42% de personas pobres. Los extremos son muy distintos: Concordia llega al 56,2% y la Ciudad de Buenos Aires tiene 11,1%, cinco veces menos.
3. **Brecha Indigencia vs. Pobreza:** En el total de los 31 aglomerados, la indigencia alcanza al 7,5% de las personas y la pobreza al 32,3%: casi 1 de cada 4 personas pobres es además indigente (no cubre ni la canasta alimentaria).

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
│   ├── top10_peores_pobreza.csv              # Exportación CSV (mejora)
│   └── top10_mejores_pobreza.csv             # Exportación CSV (mejora)
└── graficos/            # Imágenes PNG generadas por el programa
    ├── barras_region.png
    └── histog_incidencia.png
```

---

*Desarrollado para la materia Programación 1 - ISTEA.*
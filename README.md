# 📊 Analizador de Datos de Pobreza e Indigencia en Argentina (INDEC 1S 2026)

Este proyecto es una aplicación interactiva por consola desarrollada en Python para la materia **Programación 1** (ISTEA). Permite explorar, analizar estadísticamente, filtrar y visualizar el dataset oficial del INDEC correspondiente a la incidencia de la pobreza y la indigencia en los aglomerados urbanos de Argentina durante el primer semestre de 2026.

El desarrollo cumple con los estándares técnicos exigidos para la versión básica del Parcial 2: arquitectura modular (`main.py`, `analisis.py`, `graficos.py`), manejo defensivo de errores (`try-except`), registro de eventos mediante `logging`, congelamiento de dependencias e interfaz interactiva por consola.

---

## 🛠️ Requisitos Previos e Instalación Paso a Paso

### 1. Requisitos
* **Python:** Versión 3.10 o superior instalada en el sistema.
* **Git:** Para el control de versiones y clonado del repositorio.

### 2. Clonar el Repositorio
Abrí la terminal de tu sistema operativo o la terminal integrada de Visual Studio Code y ejecutá:

```bash
git clone https://github.com/LucianoMorales019/Parcial2.git
cd Parcial2
```

### 3. Creación y Activación del Entorno Virtual (`.venv`)

Para mantener las librerías aisladas y no ensuciar el Python global de tu sistema, creamos y activamos un entorno virtual:

* **Paso 3.1: Crear el entorno virtual**
  ```bash
  python -m venv .venv
  ```

* **Paso 3.2: Activar el entorno virtual**
  * **En Windows (PowerShell):**
    ```powershell
    .venv\Scripts\activate
    ```
    *(Si PowerShell bloquea la ejecución de scripts, ejecutá una vez: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`)*

  * **En Linux / macOS:**
    ```bash
    source .venv/bin/activate
    ```

> **Nota:** Al activarse correctamente, verás el prefijo `(.venv)` al comienzo de la línea de comandos en tu terminal.

### 4. Instalación de Dependencias desde `requirements.txt`

Con el entorno virtual activo `(.venv)`, instalá la versión exacta de las librerías necesarias (`pandas` y `matplotlib`):

```bash
pip install -r requirements.txt
```

---

## 🚀 Guía de Ejecución del Programa

Para iniciar el analizador de datos, ejecutá el punto de entrada principal desde la raíz del proyecto:

```bash
python main.py
```

Al ejecutarse, el programa mostrará en pantalla el menú interactivo con 6 opciones principales:

```text
==================================================
      ANALIZADOR DE DATOS DE POBREZA (INDEC)
==================================================
1. Cargar dataset
2. Ver resumen general (filas y columnas)
3. Calcular estadísticas de una columna
4. Filtrar datos por región o indicador
5. Generar y guardar gráficos PNG
6. Salir y guardar resumen en JSON
==================================================
```

### Explicación detallada de las opciones del menú (1 al 6):

* **Opción 1: Cargar dataset**
  * Carga el archivo CSV alojado en `data/pobreza_indec_1s2026_aglomerados.csv` a través de `pandas` mediante la función `cargar_dataset()` en `analisis.py`.
  * Registra la acción con éxito en el archivo `analisis.log`. Si el archivo no existe o está dañado, captura la excepción y avisa al usuario sin cerrar la aplicación.

* **Opción 2: Ver resumen general (filas y columnas)**
  * Llama a `obtener_resumen_general()` para mostrar en consola la cantidad total de registros (168 filas) y el listado de nombres de las columnas que componen el dataset.

* **Opción 3: Calcular estadísticas de una columna**
  * Solicita al usuario ingresar el nombre de una columna numérica (ej: `incidencia_pct` o `total_miles`).
  * Ejecuta la función `calcular_estadisticas_columna()` y muestra en pantalla el **promedio**, **valor mínimo**, **valor máximo** y **mediana** (redondeados a 2 decimales).
  * Guarda automáticamente estas métricas en el diccionario acumulador de la sesión.

* **Opción 4: Filtrar datos por región o indicador**
  * Permite consultar subconjuntos de datos filtrando según el tipo de indicador (`Pobreza` o `Indigencia`). Devuelve la cantidad de coincidencias halladas en el dataset.

* **Opción 5: Generar y guardar gráficos PNG**
  * Ejecuta los algoritmos del módulo `graficos.py`.
  * Filtra agregados generales para mantener consistencia estadística y genera dos visualizaciones:
    1. `graficos/barras_region.png`: Gráfico de barras con la incidencia promedio de la pobreza por región (excluyendo el total general).
    2. `graficos/histog_incidencia.png`: Histograma de frecuencias que muestra la distribución del porcentaje de pobreza en personas a lo largo de los aglomerados urbanos.

* **Opción 6: Salir y guardar resumen en JSON**
  * Finaliza de forma limpia la sesión de trabajo.
  * Exporta el estado acumulado de las estadísticas calculadas, el total de filas y las columnas del dataset al archivo estático `resumen.json` mediante el módulo nativo `json`.

---

## 📜 Registro de Eventos y Manejo de Errores (`analisis.log`)

El sistema implementa el módulo nativo `logging` de Python. Todas las interacciones importantes, eventos y fallos que ocurren durante la ejecución se registran automáticamente en el archivo `analisis.log` ubicado en la raíz del proyecto.

### ¿Cómo funciona el Log?
Cada entrada en `analisis.log` se graba con la estampa de tiempo exacta (formato `YYYY-MM-DD HH:MM:SS`), el nivel de severidad del evento (`INFO` o `ERROR`) y la descripción de la acción.

**Ejemplo de contenido en `analisis.log`:**
```text
2026-11-09 13:45:12 | INFO | Dataset cargado correctamente: pobreza_indec_1s2026_aglomerados.csv (168 filas)
2026-11-09 13:45:25 | INFO | Resumen general del dataset generado.
2026-11-09 13:45:40 | INFO | Estadísticas calculadas para la columna 'incidencia_pct'.
2026-11-09 13:46:02 | INFO | Gráfico de barras corregido guardado en: graficos/barras_region.png
2026-11-09 13:46:03 | INFO | Histograma corregido guardado en: graficos/histog_incidencia.png
2026-11-09 13:46:15 | ERROR | Columna inexistente solicitada: columna_invalida
2026-11-09 13:46:30 | INFO | Resumen de sesión exportado exitosamente a resumen.json.
```

---

## 📂 Descripción del Dataset

* **Tema:** Pobreza e Indigencia por Aglomerados Urbanos y Regiones en Argentina.
* **Fuente:** Instituto Nacional de Estadística y Censos (INDEC) / Portal Oficial Datos Argentina.
* **Ubicación:** `data/pobreza_indec_1s2026_aglomerados.csv` (168 filas).

### Estructura de Columnas:
* `periodo` *(texto)*: Período reportado (ej: "1S 2026").
* `region` *(categórica)*: Región geográfica (GBA, Cuyo, Pampeana, Patagonia, NOA, NEA).
* `area_geografica` *(categórica)*: Nombre del aglomerado urbano evaluado.
* `indicador` *(categórica)*: Tipo de tasa ("Pobreza" o "Indigencia").
* `unidad` *(categórica)*: Unidad de análisis ("Hogares" o "Personas").
* `total_miles` *(numérica)*: Cantidad absoluta proyectada expresada en miles.
* `incidencia_pct` *(numérica)*: Porcentaje de incidencia del indicador.

---

## 🔍 Conclusiones del Análisis de Datos

1. **Disparidad Regional:** La región del Noreste (NEA) presenta la mayor incidencia promedio de pobreza en personas (40.6%), mientras que la región Gran Buenos Aires y la Patagonia registran promedios comparativamente menores en términos porcentuales sobre el total de su población urbana.
2. **Distribución de Aglomerados:** La mayor concentración de aglomerados urbanos del país presenta tasas de incidencia de pobreza acumuladas en el rango intermedio de entre el 33% y el 38%.
3. **Indicadores de Indigencia:** La indigencia afecta a un subconjunto crítico que varía entre el 2% y el 10% según el aglomerado, representando una fracción severa dentro de la población total considerada en situación de pobreza.

---

## 📁 Estructura General del Proyecto

```text
Parcial2/
├── .venv/               # Entorno virtual aislado de Python (excluido en .gitignore)
├── .gitignore           # Configuración de exclusión para Git (.venv/, __pycache__/, etc.)
├── README.md            # Documentación completa y guía de ejecución del proyecto
├── requirements.txt     # Librerías externas congeladas (pandas, matplotlib)
├── main.py              # Script principal y menú interactivo por consola
├── analisis.py          # Módulo propio para carga, estadísticas, exploración y logs
├── graficos.py          # Módulo propio para la generación y guardado de gráficos PNG
├── resumen.json         # Generado automáticamente al finalizar el programa (Opción 6)
├── analisis.log         # Historial de registros de eventos y errores (logging)
├── data/
│   └── pobreza_indec_1s2026_aglomerados.csv # Dataset oficial del INDEC
└── graficos/            # Carpeta que contiene las imágenes PNG producidas por el sistema
    ├── barras_region.png
    └── histog_incidencia.png
```

---

*Desarrollado para el Parcial 2 de Programación 1 - Ciencia de Datos (ISTEA).*
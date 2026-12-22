# 01. Machine Learning Fundamentals

**Materia: Fundamentos de IA**  
**Docente: Henry Carvajal Mora**  
**Duración: 20 minutos**

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/henrycarvajal9/fundamentos-ia-labs/blob/main/laboratorios/01-fundamentos-ml/laboratorio.ipynb)

Explorarás alertas sintéticas de un asistente de IA. Aprenderás a leer CSV, Excel y texto tabulado con `pandas`, identificar características y variables objetivo, y describir patrones en datos sin etiquetas.

1. **6 min con el docente.** Abre el CSV, examina sus columnas y distingue qué puedes predecir con regresión o clasificación.
2. **6 min con el docente.** Abre el Excel y compara dos señales de monitoreo mediante un gráfico.
3. **8 min de trabajo individual.** Abre el TXT, comprueba su estructura y justifica una observación con datos.

Ejecuta primero la celda de descarga. Cuando termines, guarda tu copia desde **Archivo → Descargar → Descargar .ipynb**.

## Descarga manual

| Archivo | Contenido | Enlace |
| --- | --- | --- |
| `laboratorio.ipynb` | Notebook del estudiante | [Descargar notebook](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/01-fundamentos-ml/laboratorio.ipynb) |
| `supervision.csv` | 360 alertas con dos variables objetivo | [Descargar CSV](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/01-fundamentos-ml/datos/supervision.csv) |
| `exploracion.xlsx` | 240 alertas sin variables objetivo | [Descargar Excel](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/01-fundamentos-ml/datos/exploracion.xlsx) |
| `exploracion_practica.txt` | 72 filas del Excel en texto tabulado | [Descargar TXT](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/01-fundamentos-ml/datos/exploracion_practica.txt) |

Si el navegador muestra un archivo como texto, guárdalo con el nombre y la extensión de la tabla. Para trabajar en Jupyter local, coloca los tres conjuntos en una carpeta `datos/` junto al notebook. La celda inicial descargará solo los archivos que falten. Se requieren `pandas`, `openpyxl` y `matplotlib`.

## Diccionario de datos

Una fila representa una alerta generada durante el uso de un asistente de IA. Las características describen señales disponibles cuando se registró la alerta.

| Columna | Tipo y significado |
| --- | --- |
| `solicitudes_5min` | Entero. Número de solicitudes de la sesión en los cinco minutos anteriores. |
| `bloqueos_5min` | Entero. Número de solicitudes de esa ventana que detuvieron los controles del asistente. |
| `tokens_entrada` | Entero. Cantidad de tokens de la solicitud asociada a la alerta. |
| `documentos_recuperados` | Entero. Número de documentos que recuperó el asistente para esa solicitud. Puede faltar en el CSV para simular registros incompletos. |
| `similitud_max` | Decimal entre 0 y 1. Mayor similitud entre la solicitud y los documentos recuperados. |
| `latencia_ms` | Entero. Tiempo de procesamiento de la solicitud, en milisegundos. |
| `escalada_revision` | Objetivo categórico del CSV. Indica si el analista derivó la alerta a revisión especializada (`escalada` o `no_escalada`). |
| `minutos_revision` | Objetivo numérico del CSV. Tiempo total de revisión de la alerta, en minutos. |

Para **clasificación**, el objetivo es `escalada_revision`. Para **regresión**, es `minutos_revision`. En ambos casos, las entradas son las seis señales anteriores a la revisión. Para **agrupamiento**, el Excel contiene solo las seis señales. El TXT reproduce un subconjunto de las filas del Excel para practicar la lectura de archivos tabulados.

Los datos son sintéticos y las variables objetivo simulan decisiones y tiempos de revisión. Para regenerar los archivos con la misma semilla, ejecuta `python generar_datos.py` con `pandas` y `openpyxl` instalados.

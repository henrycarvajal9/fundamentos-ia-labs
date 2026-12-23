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

## El problema y sus características

Imagina un asistente de IA que ayuda al personal de una empresa a consultar sus documentos. Una persona puede pedirle el procedimiento para solicitar vacaciones. Si, en cambio, le pide la nómina de otro empleado y su cuenta carece de permiso para consultarla, el control de acceso impide que el asistente entregue esa información. El sistema registra esa solicitud como **bloqueada**.

Una **alerta** es un aviso que el equipo de monitoreo puede revisar. Un **bloqueo** es una acción automática del sistema sobre una solicitud. Por ejemplo, si en una sesión hubo 20 solicitudes en los cinco minutos previos a una alerta y se bloquearon 5, el registro dice que los controles detuvieron 5 de esas 20. El conteo ayuda al analista a decidir qué revisar. El motivo de cada bloqueo se tendría que comprobar en el registro correspondiente.

**Cada fila representa una alerta simulada**, también llamada *instancia*. Una **característica** o *feature* es un dato que describe esa alerta y que ya está disponible antes de que el analista la revise. Algunas características resumen lo ocurrido en los cinco minutos anteriores. Otras describen la solicitud concreta asociada a la alerta.

Esta tabla explica las seis características usando **una misma alerta del Excel** como ejemplo.

| Característica | Qué mide | Ejemplo del Excel |
| --- | --- | --- |
| `solicitudes_5min` | Cuántas solicitudes recibió el asistente en esa sesión durante los cinco minutos anteriores a la alerta. | 20 solicitudes |
| `bloqueos_5min` | Cuántas de esas solicitudes fueron detenidas por los controles del asistente. El conteo incluye únicamente solicitudes de esa misma sesión y ventana de cinco minutos. | 5 de las 20 solicitudes |
| `tokens_entrada` | Longitud de la solicitud asociada a la alerta. Un *token* es una unidad de texto que usa el modelo, como una palabra, parte de una palabra o un signo. | 743 tokens |
| `documentos_recuperados` | Cuántos documentos encontró el asistente al buscar información para esa solicitud. En algunas filas del CSV, este valor falta. | 3 documentos |
| `similitud_max` | Puntaje de cercanía entre la solicitud y el documento recuperado más parecido. Va de 0 a 1. Cuanto mayor es el puntaje, mayor es el parecido medido por el sistema. | 0,659 |
| `latencia_ms` | Tiempo que el asistente tardó en procesar la solicitud asociada a la alerta. Se mide en milisegundos. | 319 ms, aproximadamente 0,32 s |

### Qué contiene cada archivo

| Archivo | Qué contiene | Para qué lo usaremos |
| --- | --- | --- |
| CSV · `supervision.csv` | Seis características y dos resultados de la revisión humana. | Distinguir qué información entra al modelo y qué resultado podríamos predecir. |
| Excel · `exploracion.xlsx` | Seis características de 240 alertas sin resultados de revisión. | Comparar alertas y buscar patrones entre las señales. |
| TXT · `exploracion_practica.txt` | Una muestra de 72 filas del Excel con las mismas seis características. | Practicar la lectura de texto tabulado y comparar dos grupos de alertas. |

En el CSV, los resultados se conocen **después** de la revisión. `escalada_revision` indica si el analista derivó la alerta a un especialista. Es la variable objetivo de **clasificación**. `minutos_revision` cuenta cuánto duró la revisión humana. Es la variable objetivo de **regresión**. La latencia mide el tiempo de procesamiento del asistente y la duración de la revisión mide el tiempo de trabajo humano.

Los datos son sintéticos. Para regenerar los archivos con la misma semilla, ejecuta `python generar_datos.py` con `pandas` y `openpyxl` instalados.

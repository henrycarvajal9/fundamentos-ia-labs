# 04. Aprendizaje no supervisado con K-Means

**Materia** · Fundamentos de IA

**Docente** · Henry Carvajal Mora

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/henrycarvajal9/fundamentos-ia-labs/blob/main/laboratorios/04-k-means-clustering/laboratorio.ipynb)

Organiza flujos de tráfico IoT en grupos y describe sus perfiles. La parte guiada recorre la distancia euclidiana, el movimiento de los centroides, el escalamiento y la lectura de grupos de K-Means. El **trabajo autónomo vale 100 puntos** e incluye construir la curva del codo con un bucle, visualizar los grupos elegidos y responder cuatro preguntas en el notebook.

Ejecuta la primera celda para descargar el CSV. Completa las actividades de la parte B, guarda sus salidas y descarga el archivo con **Archivo → Descargar → Descargar .ipynb**.

| Archivo | Uso | Descarga |
| --- | --- | --- |
| `laboratorio.ipynb` | Notebook del estudiante | [Descargar notebook](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/04-k-means-clustering/laboratorio.ipynb) |
| `flujos_iot.csv` | Muestra de 1.200 flujos en dos cohortes | [Descargar CSV](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/04-k-means-clustering/datos/flujos_iot.csv) |

En Jupyter local, instala `pandas`, `numpy`, `matplotlib` y `scikit-learn`. Si descargas el CSV manualmente, colócalo en `datos/` junto al notebook.

## Datos y licencia

Adaptación de **B. S. Sharmila y Rohini Nagapadma (2023), RT-IoT2022, UCI Machine Learning Repository**. El conjunto de origen se distribuye bajo **Creative Commons Attribution 4.0 International (CC BY 4.0)**. [Ficha de UCI](https://archive.ics.uci.edu/dataset/942/rt-iot2022) · [DOI del conjunto](https://doi.org/10.24432/C5P338) · [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Del archivo original se seleccionaron 400 filas de cada escenario `MQTT_Publish`, `Thing_Speak` y `DDOS_Slowloris` con muestreo sin reemplazo y semillas 2026, 2027 y 2028, respectivamente. En cada escenario, las primeras 200 filas de la muestra fueron a la cohorte guiada y las siguientes 200 a la autónoma. Se mezcló el orden de las 1.200 filas con semilla 704. La proporción de escenarios es parte del diseño didáctico.

El CSV conserva `flow_duration`, `fwd_pkts_tot`, `bwd_pkts_tot` y `flow_pkts_payload.tot` con nombres en español. También incluye la cohorte de cada registro. K-Means se ajusta con las medidas del flujo seleccionadas en el notebook. [Unidades de las variables según FlowMeter](https://github.com/zeek-flowmeter/zeek-flowmeter/blob/master/README.md)

Archivo fuente UCI `rt-iot2022.zip`. SHA-256 `bcaa24d62abbb1215be576d5cf9c02dfcb0bb7c4c2f5a00e03055afaa1ed109e`.

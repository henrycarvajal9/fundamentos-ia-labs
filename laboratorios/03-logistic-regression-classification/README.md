# 03. Classification with Logistic Regression

**Materia: Fundamentos de IA**

**Docente: Henry Carvajal Mora**

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/henrycarvajal9/fundamentos-ia-labs/blob/main/laboratorios/03-logistic-regression-classification/laboratorio.ipynb)

El laboratorio usa regresión logística con scikit-learn para clasificar perfiles de dominios como legítimos o de phishing. La práctica guiada explica cómo leer las probabilidades, la matriz de confusión y las métricas mediante ejemplos, preguntas y código comentado.

Ejecuta la primera celda para descargar la muestra didáctica desde GitHub. Ejecuta las secciones en orden y contrasta tus respuestas con los ejemplos. Para guardar tu práctica, usa **Archivo → Descargar → Descargar .ipynb** con las salidas guardadas.

| Archivo | Uso | Descarga |
| --- | --- | --- |
| `laboratorio.ipynb` | Notebook del estudiante | [Descargar notebook](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/03-logistic-regression-classification/laboratorio.ipynb) |
| `phishing_dominios.csv` | Muestra didáctica de 16.000 registros | [Descargar CSV](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/03-logistic-regression-classification/datos/phishing_dominios.csv) |

En Jupyter local, instala `pandas`, `numpy`, `matplotlib` y `scikit-learn`. Si descargas el CSV manualmente, colócalo en `datos/` junto al notebook.

## Datos y licencia

Muestra adaptada de **Arvind Prasad y Shalini Chandra (2024), PhiUSIIL Phishing URL (Website), UCI Machine Learning Repository**. Se aplica la licencia **Creative Commons Attribution 4.0 International (CC BY 4.0)**. [Ficha de UCI](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) · [Artículo asociado](https://doi.org/10.1016/j.cose.2023.103545) · [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

La adaptación usa registros HTTPS. Normaliza los dominios a minúsculas, quita el prefijo `www.` y el punto final, y conserva los dominios con un nombre ASCII y un sufijo público reconocible. Se extrajo el dominio registrado con tldextract 5.3.1, usando su lista de sufijos incluida en el paquete. Después se tomaron 16.000 filas de las 184.068 elegibles con semilla 2026. Se calcularon seis indicadores a partir del dominio, se reemplazó su identificador por un código numérico y se recodificó la etiqueta a **1 = phishing, 0 = legítimo**. El CSV contiene los indicadores y los códigos, con 4.303 registros de phishing y 11.697 legítimos.

Las dos cohortes se formaron mediante `StratifiedGroupKFold(n_splits=2, shuffle=True, random_state=41)`. Cada dominio registrado pertenece a una sola cohorte. El notebook usa los 8.000 registros de la cohorte guiada y los separa por dominio para construir entrenamiento, validación y prueba. Los códigos de grupo se usan para la separación.

Archivo fuente UCI `phiusiil+phishing+url+dataset.zip`. SHA-256 `0a639fd03aea6308c5b1c10c92aa23c2ce1505447a9137271865cd0badc9a59a`.

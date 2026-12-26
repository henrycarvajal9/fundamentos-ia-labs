# 02. Data Preparation and Linear Regression

**Materia: Fundamentos de IA**

**Docente: Henry Carvajal Mora**

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/henrycarvajal9/fundamentos-ia-labs/blob/main/laboratorios/02-data-preparation-linear-regression/laboratorio.ipynb)

Aprenderás a preparar datos y evaluar una regresión lineal múltiple con `scikit-learn`. Con el docente modelarás emisiones de CO₂ y usarás z-score. En la práctica autónoma, que vale **100 puntos**, estimarás precios de vehículos usados y usarás min-max y validación cruzada con cinco pliegues.

Abre el notebook en Colab y ejecuta la primera celda. Los dos archivos se descargan desde GitHub. Completa el código y los puntos de control de la parte B. Para entregar, descarga el notebook ejecutado desde **Archivo → Descargar → Descargar .ipynb**.

## Descarga manual

| Archivo | Uso | Enlace |
| --- | --- | --- |
| `laboratorio.ipynb` | Notebook del estudiante | [Descargar notebook](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/02-data-preparation-linear-regression/laboratorio.ipynb) |
| `vehicles.csv` | Emisiones de CO₂ y especificaciones de vehículos para la parte guiada | [Descargar CSV](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/02-data-preparation-linear-regression/datos/vehicles.csv) |
| `Cars_Database.xlsx` | Precios y características de vehículos usados para la parte autónoma | [Descargar Excel](https://raw.githubusercontent.com/henrycarvajal9/fundamentos-ia-labs/main/laboratorios/02-data-preparation-linear-regression/datos/Cars_Database.xlsx) |

En Jupyter local, instala `pandas`, `numpy`, `matplotlib`, `scikit-learn` y `openpyxl`. Puedes colocar ambos archivos en una carpeta `datos/` junto al notebook o dejar que la primera celda los descargue.

Los archivos son los datos proporcionados para la práctica. El CSV también se usó en ejercicios previos de visualización y preparación de datos del curso. Para practicar la imputación en el Excel se simulan faltantes en el notebook y se conserva el archivo original.

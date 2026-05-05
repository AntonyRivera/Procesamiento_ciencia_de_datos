# 1. Abrimos la libreria de procesamiento de datos
import pandas as pd
# 2. Cargamos el dataset
def cargar_dataset(ruta):
    dataset = pd.read_csv(ruta)
    return dataset
# 3. Limpiamos el dataset
def limpiar_dataset(dataset):
    # Eliminamos filas con valores nulos
    dataset = dataset.dropna()
    # Eliminamos filas duplicadas
    dataset = dataset.drop_duplicates()
    return dataset
# 4. Normalizamos los datos
def normalizar_dataset(dataset):
    # Normalizamos las columnas numéricas
    columnas_numericas = dataset.select_dtypes(include=['float64', 'int64']).columns
    dataset[columnas_numericas] = (dataset[columnas_numericas] - dataset[columnas_numericas].min()) / (dataset[columnas_numericas].max() - dataset[columnas_numericas].min())
    return dataset
# 5. Codificamos las variables categóricas
def codificar_categoricas(dataset):
    # Codificamos las columnas categóricas utilizando one-hot encoding
    dataset = pd.get_dummies(dataset)
    return dataset
# 6. Guardamos el dataset procesado
def guardar_dataset(dataset, ruta):
    dataset.to_csv(ruta, index=False)
    
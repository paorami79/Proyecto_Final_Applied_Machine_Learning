import pandas as pd
import os

ruta = os.path.join(
os.path.dirname(__file__),
"..",
"datos",
"datos_prestamos.csv"
)

print("¿Existe el archivo?", os.path.exists(ruta))

df = pd.read_csv(ruta)

print("Primeros registros:")
print(df.head())

print("\nInformación del dataset:")
print(df.info())

print("\nEstadísticas descriptivas:")
print(df.describe())

print("\nValores nulos:")
print(df.isnull().sum())
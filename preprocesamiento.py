import pandas as pd
import os
from sklearn.preprocessing import StandardScaler

ruta = os.path.join(
os.path.dirname(__file__),
"..",
"datos",
"datos_prestamos.csv"
)

print("Ruta encontrada:", os.path.abspath(ruta))
print("¿Existe el archivo?", os.path.exists(ruta))

df = pd.read_csv(ruta)

X = df.drop('Categoria_Prestamo', axis=1)

scaler = StandardScaler()

X_normalizado = scaler.fit_transform(X)

print(X_normalizado[:5])
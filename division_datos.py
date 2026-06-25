import pandas as pd
import os
from sklearn.model_selection import train_test_split

ruta = os.path.join(
os.path.dirname(__file__),
"..",
"datos",
"datos_prestamos.csv"
)

df = pd.read_csv(ruta)

X = df.drop('Categoria_Prestamo', axis=1)
y = df['Categoria_Prestamo']

X_train, X_test, y_train, y_test = train_test_split(
X,
y,
test_size=0.2,
random_state=42
)

print("Datos de entrenamiento:", X_train.shape)
print("Datos de prueba:", X_test.shape)
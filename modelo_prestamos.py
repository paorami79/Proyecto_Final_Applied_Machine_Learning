import pandas as pd
import os

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report

ruta = os.path.join(
os.path.dirname(__file__),
"..",
"datos",
"datos_prestamos.csv"
)

df = pd.read_csv(ruta)

X = df.drop('Categoria_Prestamo', axis=1)
y = df['Categoria_Prestamo']

scaler = StandardScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
X,
y,
test_size=0.2,
random_state=42
)

modelo = LogisticRegression()

modelo.fit(X_train, y_train)

predicciones = modelo.predict(X_test)

print("Accuracy del modelo:")
print(accuracy_score(y_test, predicciones))

print("\nReporte de clasificación:")
print(classification_report(y_test, predicciones))

nuevo_cliente = [[35, 6500, 720, 2]]

nuevo_cliente = scaler.transform(nuevo_cliente)

resultado = modelo.predict(nuevo_cliente)

resultado = modelo.predict(nuevo_cliente)

if resultado[0] == 1:
   print("\nPréstamo APROBADO")
else:
   print("\nPréstamo NO APROBADO")
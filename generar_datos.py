import pandas as pd
import numpy as np

np.random.seed(42)

n = 50

edad = np.random.randint(18, 65, n)
ingresos = np.random.randint(1000, 10000, n)
puntaje = np.random.randint(300, 850, n)
prestamos_previos = np.random.randint(0, 10, n)

aprobado = []

for i in range(n):
    if ingresos[i] > 4000 and puntaje[i] > 600:
        aprobado.append(1)
    else:
        aprobado.append(0)

datos = pd.DataFrame({
    'Edad': edad,
    'Ingresos_Mensuales': ingresos,
    'Puntaje_Crediticio': puntaje,
    'Prestamos_Previos': prestamos_previos,
    'Categoria_Prestamo': aprobado
})

datos.to_csv('../datos/datos_prestamos.csv', index=False)

print("Archivo generado correctamente")
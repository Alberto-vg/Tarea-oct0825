import numpy as np
import matplotlib.pyplot as plt

# Generar valores de x
x = np.arange(-1, 4, 0.01)

# Función f(x) = x^2
y = x ** 2

# Tangente en (1,1) con pendiente m = 2
m = 2
y_tan = m * (x - 1) + 1

# Graficar función y tangente
plt.plot(x, y)
plt.plot(x, y_tan)

# Etiquetas simples
plt.title("f(x) = x^2  m=2  (1,1)")
plt.xlabel("x")
plt.ylabel("y")

# Mostrar gráfica
plt.show()


import numpy as np
import matplotlib.pyplot as plt

# Generar los valores de x en el intervalo [-1, 4] con incremento de 0.01
x = np.arange(-1, 4, 0.01)

# Evaluar la función f(x) = x^2
y = x ** 2

# Graficar la función
plt.plot(x, y)

# Agregar etiquetas básicas
plt.title("Gráfica de f(x) = x^2")
plt.xlabel("x")
plt.ylabel("f(x)")

# Mostrar la gráfica
plt.show()


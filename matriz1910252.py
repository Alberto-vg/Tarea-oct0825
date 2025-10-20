import numpy as np
import matplotlib.pyplot as plt

# Crear imagen 256x256
img = np.zeros((256, 256))

# Dibujar línea entre dos puntos
def dibujar_linea(img, x1, y1, x2, y2):
    for t in np.linspace(0, 1, 600):
        x = int(x1 + t * (x2 - x1))
        y = int(y1 + t * (y2 - y1))
        if 0 <= x < 256 and 0 <= y < 256:
            img[y, x] = 1

# Generar 20 líneas
for i in range(20):
    x1 = np.random.randint(0, 256)
    y1 = np.random.randint(0, 256)
    x2 = np.random.randint(0, 256)
    y2 = np.random.randint(0, 256)
    dibujar_linea(img, x1, y1, x2, y2)

    # Calcular pendiente y ángulo solo de la primera
    if i == 0:
        dx = x2 - x1
        dy = y2 - y1
        if dx == 0:
            m = "infinita"
            ang = 90
        else:
            m = dy / dx
            ang = np.degrees(np.arctan2(dy, dx))
        print("Pendiente:", m)
        print("Ángulo:", ang)

# Mostrar imagen y ángulo
plt.imshow(img)
plt.text(10, 20, "Ángulo: " + str(round(ang, 2)) + "°", color='red')
plt.show()


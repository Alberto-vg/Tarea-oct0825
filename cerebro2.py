# Diccionario con estructuras cerebrales
estructuras = {
    "1": "Corteza cerebral: Encargada de funciones superiores como el pensamiento, la memoria y la percepción.",
    "2": "Hipotálamo: Regula funciones como la temperatura corporal, el hambre, la sed y el sueño.",
    "3": "Tálamo: Actúa como centro de relevo para la información sensorial que va hacia la corteza.",
    "4": "Cerebelo: Coordina los movimientos, el equilibrio y la postura.",
    "5": "Amígdala: Participa en las emociones, especialmente en el miedo y la respuesta ante amenazas."
}

# Mostrar lista
print("Selecciona una estructura cerebral:")
print("1 - Corteza cerebral")
print("2 - Hipotálamo")
print("3 - Tálamo")
print("4 - Cerebelo")
print("5 - Amígdala")

# Leer la opción del usuario (como texto)
opcion = input("\nEscribe el número de la estructura para obtener información a detalle (1-5): ")

# Mostrar la información
if opcion in estructuras:
    print("\nInformación:", estructuras[opcion])
else:
    print("\nOpción no válida.")


import matplotlib.pyplot as plt
import numpy as np

# --- Definición de la función de ejemplo ---
# Para simular la forma de la gráfica, usaremos una combinación de funciones.
# Puedes cambiar esta función por la que necesites si tienes una específica.
def f(x):
    return 0.5 * np.sin(x * 2) + 0.3 * np.cos(x * 5) + 0.8 * np.exp(-(x-4)**2 / 2) - 0.1 * x

# --- Parámetros de la gráfica ---
a = 2.0  # Límite inferior
b = 8.0  # Límite superior
num_points = 500 # Puntos para dibujar la curva suave
num_intervals = 5 # Número de subintervalos para las líneas discontinuas (ajusta si quieres más o menos)

# --- Generar datos para la curva f(x) ---
x_curve = np.linspace(a - 1, b + 1, num_points) # Un rango un poco más amplio para la curva
y_curve = f(x_curve)

# --- Configurar la gráfica ---
plt.figure(figsize=(10, 6))

# Dibujar los ejes
plt.axhline(0, color='black', linewidth=0.8, linestyle='-') # Eje X
plt.axvline(0, color='black', linewidth=0.8, linestyle='-') # Eje Y

# Dibujar la función f(x)
plt.plot(x_curve, y_curve, color='black', linewidth=2, label='f(x)')

# --- Añadir los puntos (a, f(a)) y (b, f(b)) ---
plt.plot(a, f(a), 'o', color='black', markersize=6)
plt.text(a - 0.5, f(a) + 0.2, f'$(a, f(a))$', fontsize=12, verticalalignment='bottom')

plt.plot(b, f(b), 'o', color='black', markersize=6)
plt.text(b + 0.1, f(b) + 0.2, f'$(b, f(b))$', fontsize=12, verticalalignment='bottom')

# --- Añadir las líneas discontinuas en los subintervalos ---
x_intervals = np.linspace(a, b, num_intervals + 1) # Puntos para los intervalos (incluye a y b)
for i, x_val in enumerate(x_intervals):
    # Línea vertical discontinua desde el eje X hasta la curva
    plt.plot([x_val, x_val], [0, f(x_val)], color='gray', linestyle='--', linewidth=0.8)
    
    # Dibujar la etiqueta 'a' y 'b'
    if i == 0:
        plt.text(x_val, -0.5, '$a$', ha='center', fontsize=12)
    elif i == len(x_intervals) - 1:
        plt.text(x_val, -0.5, '$b$', ha='center', fontsize=12)

# --- Añadir el nombre de la función y los ejes ---
plt.text(6.5, f(6.5) + 0.5, '$f(x)$', fontsize=14, ha='center', va='bottom')
plt.xlabel('X', fontsize=14, loc='right')
plt.ylabel('Y', fontsize=14, loc='top', rotation=0)

# --- Configurar límites y ticks de los ejes ---
plt.xlim(a - 1.5, b + 1.5)
plt.ylim(np.min(y_curve) - 1, np.max(y_curve) + 1)

# Eliminar los ticks del eje X y Y para que quede más limpia como la original
plt.xticks([])
plt.yticks([])


plt.box(False)

plt.title('Representación de una Función y sus Subintervalos', fontsize=16)
plt.grid(False) 
plt.tight_layout() 
plt.show()
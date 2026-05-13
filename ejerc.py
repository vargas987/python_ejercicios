import numpy as np
import matplotlib.pyplot as plt
from scipy.misc import derivative


def runge_function(x):
    """Función de Runge: f(x) = 1 / (1 + 25x^2)"""
    return 1.0 / (1.0 + 25.0 * x**2)

# --- 2. Preparación para el Cálculo Numérico ---
intervalo_min = -0.5
intervalo_max = 0.5
num_puntos = 1000  # Número de puntos para una evaluación fina
h = 1e-6           # Paso pequeño para la derivada (similar al requisito de Richardson)

# Crear un array de puntos x dentro del intervalo
X_puntos = np.linspace(intervalo_min, intervalo_max, num_puntos)

# --- 3. Evaluar la Derivada Numérica (usando scipy.misc.derivative con Richardson) ---
# La función derivative utiliza un método de diferencia central con extrap. de Richardson
# para una alta precisión.
f_prima_numerica = derivative(runge_function, X_puntos, dx=h, n=1, order=3)

# --- 4. Encontrar el Mínimo/Máximo (Punto Crítico) ---
# Un mínimo/máximo ocurre donde la derivada f'(x) es igual a cero.

# Encontrar el índice donde el valor absoluto de la derivada es mínimo
indice_min_derivada = np.argmin(np.abs(f_prima_numerica))

x_min_encontrado = X_puntos[indice_min_derivada]
derivada_en_x_min = f_prima_numerica[indice_min_derivada]
f_min_encontrado = runge_function(x_min_encontrado)

# --- 5. Mostrar Resultados ---
print("--- Resultados de Optimización Numérica ---")
print(f"Punto Crítico (donde f'(x) ≈ 0): x = {x_min_encontrado:.8f}")
print(f"Valor Mínimo de f'(x) en ese punto: {derivada_en_x_min:.2e}")
print(f"Valor de la función f(x) en el mínimo: {f_min_encontrado:.8f}")

# --- 6. Análisis Analítico (Verificación) ---
# Derivada analítica: f'(x) = -50x / (1 + 25x^2)^2
# Igualando a cero: -50x = 0  => x = 0.0
x_analitico = 0.0
f_analitico = runge_function(x_analitico)

print("\n--- Verificación Analítica ---")
print(f"Valor exacto del Mínimo (analítico): x = {x_analitico:.8f}")
print(f"Valor de la función en el mínimo: f(x) = {f_analitico:.8f}")

# --- 7. Generación de Gráficas ---
Y_puntos = runge_function(X_puntos)

plt.figure(figsize=(12, 5))

# Gráfica 1: Función de Runge f(x)
plt.subplot(1, 2, 1)
plt.plot(X_puntos, Y_puntos, label='f(x) = 1 / (1 + 25x²)', color='blue')
plt.scatter(x_min_encontrado, f_min_encontrado, color='red', marker='o', 
            label=f'Mínimo Numérico (x ≈ {x_min_encontrado:.4f})', zorder=5)
plt.scatter(x_analitico, f_analitico, color='green', marker='x', 
            label=f'Máximo Analítico (x = {x_analitico:.4f})', zorder=5) # ¡Es un máximo!
plt.title('Función de Runge f(x)')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)

# Gráfica 2: Derivada f'(x)
plt.subplot(1, 2, 2)
plt.plot(X_puntos, f_prima_numerica, label="f'(x) Numérica", color='orange')
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.scatter(x_min_encontrado, derivada_en_x_min, color='red', marker='o', zorder=5)
plt.title("Derivada f'(x) (Buscando el cruce por Cero)")
plt.xlabel('x')
plt.ylabel("f'(x)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Definición de la Función de Runge ---
def runge_function(x):
    """Función de Runge: f(x) = 1 / (1 + 25x^2)"""
    return 1.0 / (1.0 + 25.0 * x**2)

# --- 2. Fórmula de Diferenciación O(h^4) ---
# Implementación de la fórmula de alta exactitud de tu primera imagen.
def dif_alta_exactitud_O4(F, X, H):
    """Calcula la primera derivada de F(x) en X usando la fórmula centrada O(h^4)."""
    # f'(x) ≈ [f(x - 2h) - 8f(x - h) + 8f(x + h) - f(x + 2h)] / (12h)
    V1 = F(X - 2 * H)
    V2 = F(X - H)
    V3 = F(X + H)
    V4 = F(X + 2 * H)
    return (V1 - 8 * V2 + 8 * V3 - V4) / (12 * H)

# --- 3. Preparación para el Cálculo Numérico ---
intervalo_min = -0.5
intervalo_max = 0.5
num_puntos = 1000  # Puntos para evaluar y graficar
h = 1e-3           # Paso pequeño para la derivada O(h^4)

# Crear un array de puntos x dentro del intervalo
X_puntos = np.linspace(intervalo_min, intervalo_max, num_puntos)

# --- 4. Evaluar la Derivada Numérica en cada punto ---
# Crear un array vacío para guardar los resultados de la derivada
f_prima_numerica = np.empty_like(X_puntos)

# Calcular la derivada para cada punto en el intervalo
for i, x_val in enumerate(X_puntos):
    f_prima_numerica[i] = dif_alta_exactitud_O4(runge_function, x_val, h)

# --- 5. Encontrar el Punto Crítico ---
# El punto crítico ocurre donde el valor absoluto de la derivada es mínimo (más cercano a cero).
indice_min_derivada = np.argmin(np.abs(f_prima_numerica))

x_critico = X_puntos[indice_min_derivada]
derivada_en_critico = f_prima_numerica[indice_min_derivada]
f_critico = runge_function(x_critico)

# --- 6. Mostrar Resultados ---
print("--- Resultados de Optimización Numérica (Usando O(h^4)) ---")
print(f"Punto Crítico (donde f'(x) ≈ 0): x = {x_critico:.8f}")
print(f"Valor Mínimo de f'(x) en ese punto: {derivada_en_critico:.2e}")
print(f"Valor de la función f(x) en el punto crítico: {f_critico:.8f}")

# El resultado analítico es x=0.0 (un Máximo local)
print(f"\nVerificación Analítica: El punto crítico exacto es x = 0.0.")

# --- 7. Generación de Gráficas ---
Y_puntos = runge_function(X_puntos)

plt.figure(figsize=(12, 5))

# Gráfica 1: Función de Runge f(x)
plt.subplot(1, 2, 1)
plt.plot(X_puntos, Y_puntos, label='f(x) = 1 / (1 + 25x²)', color='blue')
plt.scatter(x_critico, f_critico, color='red', marker='o', 
            label=f'Punto Crítico Numérico (x ≈ {x_critico:.4f})', zorder=5)
plt.title('Función de Runge f(x) en [-0.5, 0.5]')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)

# Gráfica 2: Derivada f'(x)
plt.subplot(1, 2, 2)
plt.plot(X_puntos, f_prima_numerica, label="f'(x) Numérica (O(h^4))", color='orange')
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.scatter(x_critico, derivada_en_critico, color='red', marker='o', zorder=5)
plt.title("Derivada f'(x) (Buscando el cruce por Cero)")
plt.xlabel('x')
plt.ylabel("f'(x)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
import numpy as np

# 1. Función para calcular la derivada
def calcular_derivada_exacta(F, X, H):
    # Calcular los valores de la función en los puntos requeridos
    V1 = F(X - 2 * H)
    V2 = F(X - H)
    V3 = F(X + H)
    V4 = F(X + 2 * H)
    
    # Aplicar la fórmula de diferencias centradas O(h^4)
    DERIVADA = (V1 - 8 * V2 + 8 * V3 - V4) / (12 * H)
    return DERIVADA

# 2. Definición de la función a derivar
# Ejemplo: f(x) = sin(x)
def mi_funcion_f(x):
    return np.sin(x)

# 3. Definición de parámetros
punto_x = np.pi / 2  # Queremos calcular la derivada en x = pi/2
paso_h = 0.1         # Tamaño del paso

# 4. Cálculo
derivada_calculada = calcular_derivada_exacta(mi_funcion_f, punto_x, paso_h)

# 5. Salida (La derivada exacta de sin(x) es cos(x), y cos(pi/2) = 0)
print(f"La derivada aproximada es: {derivada_calculada}")
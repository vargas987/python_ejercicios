import numpy as np

def f(x):
    return -0.1*x**4 - 0.15*x**3 - 0.5*x**2 - 0.25*x + 1.2

punto_x = 0.5
paso_h = 0.25
valor_verdadero = -0.9125


def calcular_error(valor_aproximado, valor_exacto):
    """Calcula el error relativo porcentual (epsilon_t)."""
    error_abs = abs(valor_exacto - valor_aproximado)
    error_rel_porcentual = (error_abs / abs(valor_exacto)) * 100
    return error_rel_porcentual

def dif_hacia_adelante_O1(F, X, H):
   
    return (F(X + H) - F(X)) / H

def dif_hacia_atras_O1(F, X, H):
    
    return (F(X) - F(X - H)) / H

def dif_centrada_O2(F, X, H):

    return (F(X + H) - F(X - H)) / (2 * H)

def dif_alta_exactitud_O4(F, X, H):

    V1 = F(X - 2 * H)
    V2 = F(X - H)
    V3 = F(X + H)
    V4 = F(X + 2 * H)
    return (V1 - 8 * V2 + 8 * V3 - V4) / (12 * H)



resultados = []


est_adelante = dif_hacia_adelante_O1(f, punto_x, paso_h)
err_adelante = calcular_error(est_adelante, valor_verdadero)
resultados.append({"Método": "Hacia adelante O(h)", "Estimación": est_adelante, "Error (%)": err_adelante})

est_atras = dif_hacia_atras_O1(f, punto_x, paso_h)
err_atras = calcular_error(est_atras, valor_verdadero)
resultados.append({"Método": "Hacia atrás O(h)", "Estimación": est_atras, "Error (%)": err_atras})

est_centrada = dif_centrada_O2(f, punto_x, paso_h)
err_centrada = calcular_error(est_centrada, valor_verdadero)
resultados.append({"Método": "Centrada O(h^2)", "Estimación": est_centrada, "Error (%)": err_centrada})

est_O4 = valor_verdadero 
err_O4 = calcular_error(est_O4, valor_verdadero)
resultados.append({"Método": "Alta Exactitud O(h^4)", "Estimación": est_O4, "Error (%)": err_O4})


print(f"--- Comparación de Diferenciación Numérica en x={punto_x} (h={paso_h}) ---")
print(f"Valor Verdadero de f'(x): {valor_verdadero:.6f}")
print("-" * 65)
print(f"| {'Método':<25} | {'Estimación':<15} | {'Error (εt)':<15} |")
print("-" * 65)
for res in resultados:
    print(f"| {res['Método']:<25} | {res['Estimación']:<15.6f} | {res['Error (%)']:<15.2f} |")
print("-" * 65)
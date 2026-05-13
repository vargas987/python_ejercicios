import numpy as np


def f(x):
    return -0.1*x**4 - 0.15*x**3 - 0.5*x**2 - 0.25*x + 1.2

punto_x = 0.5
paso_h = 0.25
valor_verdadero = -0.9125


def calcular_derivada_O4(F, X, H):

    V1 = F(X - 2 * H)  
    V2 = F(X - H)      
    V3 = F(X + H)      
    V4 = F(X + 2 * H)  
    
    
    numerador = V1 - 8 * V2 + 8 * V3 - V4
    denominador = 12 * H
    
    derivada_aproximada = numerador / denominador
    return derivada_aproximada


derivada_calculada = calcular_derivada_O4(f, punto_x, paso_h)


error_absoluto = abs(valor_verdadero - derivada_calculada)
error_relativo_porcentual = (error_absoluto / abs(valor_verdadero)) * 100

print("--- Resultados de la Diferenciación O(h^4) ---")
print(f"Punto (x): {punto_x}")
print(f"Paso (h): {paso_h}")
print(f"Valor Verdadero de f'(x): {valor_verdadero:.6f}")
print("-" * 35)
print(f"Estimación con O(h^4): {derivada_calculada:.6f}")
print(f"Error Relativo Porcentual (εt): {error_relativo_porcentual:.2f}%")
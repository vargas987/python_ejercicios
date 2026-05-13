import numpy as np
def algoritmo_simpson_compuesto(F, A, B, N):
    S1 = 0.0 
    S2 = 0.0  
    X = A
    H = (B - A) / N
    I = 1
    while I <= N / 2 - 1:
        X = X + H
        S1 = S1 + F(X)
        X = X + H
        S2 = S2 + F(X)
        I = I + 1
    X = X + H
    S1 = S1 + F(X)
    AREA = (H / 3) * (F(A) + 4 * S1 + 2 * S2 + F(B))
    return AREA
def mi_funcion_f(X):
    """Función a integrar: f(x) = x^3"""
    return X**3
A = 0.0
B = 2.0
N = 100
AREA_FINAL = algoritmo_simpson_compuesto(
    F=mi_funcion_f,
    A=A,
    B=B,
    N=N
)

print(f"El área aproximada AREA es: **{AREA_FINAL}**")
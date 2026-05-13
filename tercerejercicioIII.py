
import sympy as sp
import numpy as np
import pandas as pd

a = 0  
b = 2  
h = (b - a) / 2 

x = sp.Symbol('x')
funciones = {
    'x^2': x**2,
    'x^4': x**4,
    '(x + 1)^-1': (x + 1)**(-1),
    'sqrt(1 + x^2)': sp.sqrt(1 + x**2),
    'sen(x)': sp.sin(x),
    'e^x': sp.exp(x)
}

f_np = {key: sp.lambdify(x, func, "numpy") for key, func in funciones.items()}



def valor_exacto(f_sym, a, b):
    """Calcula la integral definida simbólicamente."""
    return float(sp.integrate(f_sym, (x, a, b)))

def regla_trapezoidal_simple(f_np, a, b):
    """Aproxima la integral usando la Regla Trapezoidal Simple (n=1)."""

    return (b - a) / 2 * (f_np(a) + f_np(b))

def regla_simpson_1_3_simple(f_np, a, b):
    """Aproxima la integral usando la Regla de Simpson Simple (n=2)."""
   
    h_val = (b - a) / 2
    x_mid = a + h_val
    return (h_val / 3) * (f_np(a) + 4 * f_np(x_mid) + f_np(b))

resultados = []
nombres_columnas = ['(a) x^2', '(b) x^4', '(c) (x + 1)^-1', '(d) sqrt(1 + x^2)', '(e) sen x', '(f) e^x']
indice_funciones = list(funciones.keys())

for i, nombre_col in enumerate(nombres_columnas):
    nombre_func = indice_funciones[i]
    f_sym = funciones[nombre_func]
    f_num = f_np[nombre_func]
    
 
    exacto = valor_exacto(f_sym, a, b)
    
    trapezoidal = regla_trapezoidal_simple(f_num, a, b)
    
    simpson = regla_simpson_1_3_simple(f_num, a, b)
    
    resultados.append({
        'f(x)': nombre_col,
        'Valor exacto': f'{exacto:.3f}',
        'Trapezoidal': f'{trapezoidal:.3f}',
        'De Simpson': f'{simpson:.3f}'
    })

df = pd.DataFrame(resultados).set_index('f(x)').T

print(f"✅ Tabla 4 de Integración Numérica en [0, 2] con n=1 (Trapezoidal) y n=2 (Simpson):")
print("-" * 85)
print(df)
print("-" * 85)

import sympy as sp
import numpy as np

x = sp.Symbol('x')

f_sym = 4 * x**(sp.Rational(13, 5)) - 9 * x

def f_num(x_val):
    """
    Función numérica para evaluar en puntos (usando numpy).
    Utiliza np.power para manejar potencias con exponentes fraccionarios.
    """
    return 4 * np.power(x_val, 13/5) - 9 * x_val


a = 2
b = 4

print(f"La función simbólica es: f(x) = {f_sym}")
print("-" * 50)
print(f"Evaluación numérica en el límite inferior (x={a}): f({a}) = {f_num(a):.4f}")
print(f"Evaluación numérica en el límite superior (x={b}): f({b}) = {f_num(b):.4f}")


f_lambda = sp.lambdify(x, f_sym, "numpy")
print(f"Evaluación con lambdify en x={3}: f(3) = {f_lambda(3):.4f}")
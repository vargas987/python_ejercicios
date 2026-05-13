import numpy as np
import sympy as sp
import pandas as pd

a, b = 0, 2
x = sp.Symbol('x')

funcs = {
    "x^2": x**2,
    "x^4": x**4,
    "(x+1)^-1": 1/(x+1),
    "sqrt(1+x^2)": sp.sqrt(1 + x**2),
    "sin(x)": sp.sin(x),
    "exp(x)": sp.exp(x)
}

filas = []
for nombre, expr in funcs.items():
    f_num = sp.lambdify(x, expr, 'numpy')
    exacto = float(sp.integrate(expr, (x, a, b)).evalf())
    f0 = f_num(a)
    f1 = f_num((a + b) / 2)
    f2 = f_num(b)
    trap = (b - a) / 2 * (f0 + f2)
    simpson = (b - a) / 6 * (f0 + 4 * f1 + f2)
    filas.append([nombre, round(exacto, 3), round(trap, 3), round(simpson, 3)])

tabla = pd.DataFrame(filas, columns=["f(x)", "Valor exacto", "Trapecio", "Simpson"])
print(tabla.to_string(index=False))
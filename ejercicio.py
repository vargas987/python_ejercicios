import numpy as np
from sympy import symbols, sin, cos, diff, pi, Abs
from sympy.utilities.lambdify import lambdify

a = np.pi / 2
b = 3 * np.pi / 2
n = 12 
h = (b - a) / n  

print("--- Parámetros ---")
print(f"Límite inferior (a): {a/np.pi}*pi")
print(f"Límite superior (b): {b/np.pi}*pi")
print(f"Número de subintervalos (n): {n}")
print(f"Paso (h): {h/np.pi:.4f}*pi")
print("-" * 30)

def f(x):
    """Función: f(x) = sen^2(x) * cos^3(x)"""
    return (np.sin(x)**2) * (np.cos(x)**3)

def F(x):
    """Primitiva de la función f(x)"""
    return (np.sin(x)**3 / 3) - (np.sin(x)**5 / 5)

I_exacto = F(b) - F(a)
print("a) Valor Exacto:")
print(f"I_exacto = F({b/np.pi}*pi) - F({a/np.pi}*pi)")
print(f"Valor Exacto: {I_exacto:.16f} (que es -4/15)")
print("-" * 30)

x = np.linspace(a, b, n + 1)

y = f(x)

I_aprox = (h / 2) * (y[0] + 2 * np.sum(y[1:n]) + y[n])
print("b) Valor Aproximado (Método del Trapecio):")
print(f"Valor Aproximado (n={n}): {I_aprox:.16f}")
print("-" * 30)

E_real = np.abs(I_exacto - I_aprox)
print("c) Error Real:")
print(f"E_real = |{I_exacto:.16f} - {I_aprox:.16f}|")
print(f"Error Real: {E_real:.16f}")
print("-" * 30)

print("d) Error Estimado (Cota de Error):")

x_sym = symbols('x')
f_sym = sin(x_sym)**2 * cos(x_sym)**3


f_prime_sym = diff(f_sym, x_sym)

f_double_prime_sym = diff(f_prime_sym, x_sym)

print("f''(x) (simbólica):")
print(f_double_prime_sym) 


f_double_prime_func = lambdify(x_sym, f_double_prime_sym, "numpy")


x_test = np.linspace(a, b, 1000)
y_double_prime_abs = np.abs(f_double_prime_func(x_test))
M2 = np.max(y_double_prime_abs) 

print(f"\nMáximo de |f''(x)| en el intervalo [a, b] (M2): {M2:.16f}")

E_estimado = (b - a) * (h**2) / 12 * M2
print(f"\nCota de Error: E_T <= [ (b-a) * h^2 / 12 ] * M2")
print(f"E_T <= [ ({b-a:.4f}) * ({h:.4f}^2) / 12 ] * {M2:.16f}")
print(f"Error Estimado (Cota): {E_estimado:.16f}")
print("-" * 30)


print("\n--- Verificación ---")
print(f"¿Se cumple E_real <= E_estimado? ({E_real:.16f} <= {E_estimado:.16f})")
print(f"Respuesta: {E_real <= E_estimado}")
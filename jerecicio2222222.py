import sympy as sp
import numpy as np

x = sp.Symbol('x')

f_sym = 4*x**(sp.Rational(13, 5)) - 9*x
a = 2 
b = 4 
n = 12 

print(f"Función a integrar: f(x) = {f_sym}")
print(f"Límites de integración: [{a}, {b}]")
print("-" * 50)


F_sym = sp.integrate(f_sym, x)
print(f"Función integrada (Antiderivada): F(x) = {F_sym}")

Valor_Exacto = F_sym.subs(x, b) - F_sym.subs(x, a)
Valor_Exacto_float = float(Valor_Exacto)

print(f"\n✅ a) Valor Exacto de la integral I = F(b) - F(a):")
print(f"   I = {Valor_Exacto}")
print(f"   I ≈ {Valor_Exacto_float:.8f}")

print("-" * 50)


def simpson_1_3(f, a, b, n):
    """Implementación del Método Compuesto de Simpson 1/3."""
    if n % 2 != 0:
        raise ValueError("n (número de subintervalos) debe ser un número par para Simpson 1/3.")
    
    h = (b - a) / n
    x_val = np.linspace(a, b, n + 1)
    
    f_np = sp.lambdify(x, f, "numpy")
    y_val = f_np(x_val)
    
    
    
    sum_odd = np.sum(y_val[1:-1:2]) 
    sum_even = np.sum(y_val[2:-1:2])
    
    I_aprox = (h / 3) * (y_val[0] + 4 * sum_odd + 2 * sum_even + y_val[-1])
    return I_aprox

Valor_Aproximado = simpson_1_3(f_sym, a, b, n)

print(f"✅ b) Valor Aproximado por el Método de Simpson 1/3 (n={n}):")
print(f"   h = (b-a)/n = ({b}-{a})/{n} = { (b-a)/n }")
print(f"   I_aprox ≈ {Valor_Aproximado:.8f}")

print("-" * 50)

Error_Real = abs(Valor_Exacto_float - Valor_Aproximado)

print(f"✅ c) Error Real (Absoluto):")
print(f"   |Valor Exacto - Valor Aproximado|")
print(f"   Error_Real ≈ {Error_Real:.8f}")

print("-" * 50)



f_prime_4_sym = sp.diff(f_sym, x, 4)
print(f"Cuarta Derivada: f''''(x) = {f_prime_4_sym}")

x_eval = np.linspace(a, b, 100)
f_prime_4_np = sp.lambdify(x, f_prime_4_sym, "numpy")
max_abs_f_4 = np.max(np.abs(f_prime_4_np(x_eval)))


h = (b - a) / n
Error_Estimado = ((b - a) * h**4 / 180) * max_abs_f_4

print(f"\nMáximo de |f''''(x)| en [2, 4] ≈ {max_abs_f_4:.8f}")
print(f"Fórmula del Error Estimado: E_est ≈ (b-a) * h^4 / 180 * max|f''''(x)|")
print(f"E_est ≈ ({b-a}) * ({h})**4 / 180 * {max_abs_f_4}")

print(f"\n✅ d) Error Estimado (Cota Superior del Error de Truncamiento):")
print(f"   Error_Estimado ≈ {Error_Estimado:.8f}")

print("-" * 50)
import numpy as np

def f(x):
    return x*3 + 2*x*2 + x

def f_prima(x):
    return 3*x**2 + 4*x + 1

x = 3.0
h = 0.01

valor_verdadero = f_prima(x)

def diferencia_adelante_orden2(f, x, h):
    return (-f(x + 2*h) + 4*f(x + h) - 3*f(x)) / (2*h)

def diferencia_atras_orden2(f, x, h):
    return (f(x - 2*h) - 4*f(x - h) + 3*f(x)) / (2*h)

def diferencia_centrada_orden2(f, x, h):
    return (f(x + h) - f(x - h)) / (2*h)

def diferencia_centrada_orden4(f, x, h):
    return (-f(x + 2*h) + 8*f(x + h) - 8*f(x - h) + f(x - 2*h)) / (12*h)

estimacion_adelante = diferencia_adelante_orden2(f, x, h)
estimacion_atras = diferencia_atras_orden2(f, x, h)
estimacion_centrada = diferencia_centrada_orden2(f, x, h)
estimacion_centrada_h4 = diferencia_centrada_orden4(f, x, h)

import numpy as np

def f(x):
    return np.cos(x)

def f_prima(x):
    return -np.sin(x)

x = np.pi / 3
h = 0.001

valor_verdadero = f_prima(x)

def diferencia_adelante_orden2(f, x, h):
    return (-f(x + 2*h) + 4*f(x + h) - 3*f(x)) / (2*h)

def diferencia_atras_orden2(f, x, h):
    return (f(x - 2*h) - 4*f(x - h) + 3*f(x)) / (2*h)

def diferencia_centrada_orden2(f, x, h):
    return (f(x + h) - f(x - h)) / (2*h)

def diferencia_centrada_orden4(f, x, h):
    return (-f(x + 2*h) + 8*f(x + h) - 8*f(x - h) + f(x - 2*h)) / (12*h)

estimacion_adelante = diferencia_adelante_orden2(f, x, h)
estimacion_atras = diferencia_atras_orden2(f, x, h)
estimacion_centrada = diferencia_centrada_orden2(f, x, h)
estimacion_centrada_h4 = diferencia_centrada_orden4(f, x, h)

error_adelante = estimacion_adelante - valor_verdadero
error_atras = estimacion_atras - valor_verdadero
error_centrada = estimacion_centrada - valor_verdadero
error_centrada_h4 = estimacion_centrada_h4 - valor_verdadero

error_porcentual_adelante = (error_adelante / valor_verdadero) * 100
error_porcentual_atras = (error_atras / valor_verdadero) * 100
error_porcentual_centrada = (error_centrada / valor_verdadero) * 100
error_porcentual_centrada_h4 = (error_centrada_h4 / valor_verdadero) * 100

print("=" * 80)
print("EJERCICIO 2: FUNCIÓN TRIGONOMÉTRICA")
print("=" * 80)
print(f"\nFunción: f(x) = cos(x)")
print(f"Derivada exacta: f'(x) = -sin(x)")
print(f"Punto de evaluación: x = π/3 = {x:.10f} radianes (60 grados)")
print(f"Tamaño de paso: h = {h}")
print(f"\nValor verdadero de f'(π/3) = -sin(π/3) = {valor_verdadero:.10f}")
print(f"Valor teórico: -√3/2 ≈ -0.86602540")
print("=" * 80)

print("\n1. DIFERENCIA HACIA ADELANTE O(h²):")
print(f"   Fórmula: [-f(x+2h) + 4f(x+h) - 3f(x)] / (2h)")
print(f"   Estimación: {estimacion_adelante:.10f}")
print(f"   Error: {error_adelante:.10e}")
print(f"   Error porcentual: {error_porcentual_adelante:.6f}%")

print("\n2. DIFERENCIA HACIA ATRÁS O(h²):")
print(f"   Fórmula: [f(x-2h) - 4f(x-h) + 3f(x)] / (2h)")
print(f"   Estimación: {estimacion_atras:.10f}")
print(f"   Error: {error_atras:.10e}")
print(f"   Error porcentual: {error_porcentual_atras:.6f}%")

print("\n3. DIFERENCIA CENTRADA O(h²):")
print(f"   Fórmula: [f(x+h) - f(x-h)] / (2h)")
print(f"   Estimación: {estimacion_centrada:.10f}")
print(f"   Error: {error_centrada:.10e}")
print(f"   Error porcentual: {error_porcentual_centrada:.6f}%")

print("\n4. DIFERENCIA CENTRADA O(h⁴) - ALTA EXACTITUD:")
print(f"   Fórmula: [-f(x+2h) + 8f(x+h) - 8f(x-h) + f(x-2h)] / (12h)")
print(f"   Estimación: {estimacion_centrada_h4:.10f}")
print(f"   Error: {error_centrada_h4:.10e}")
print(f"   Error porcentual: {error_porcentual_centrada_h4:.6f}%")

print("\n" + "=" * 80)
print("RESUMEN DE ERRORES ABSOLUTOS:")
print("=" * 80)
print(f"  Hacia adelante O(h²):    {abs(error_adelante):.10e}")
print(f"  Hacia atrás O(h²):       {abs(error_atras):.10e}")
print(f"  Centrada O(h²):          {abs(error_centrada):.10e}")
print(f"  Centrada O(h⁴):          {abs(error_centrada_h4):.10e}")
print("=" * 80)
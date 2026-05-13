import numpy as np
import matplotlib.pyplot as plt
import math

def derivada_central_base(f, X, H):
    return (f(X + H) - f(X - H)) / (2 * H)

def extrapolacion_richardson(A1, A2):
    return (4 * A2 - A1) / 3.0

def ejecutar_richardson(f, x_i, h_inicial):
    h_reducido = h_inicial / 2
    A1 = derivada_central_base(f, x_i, h_inicial)
    A2 = derivada_central_base(f, x_i, h_reducido)
    D_mejorada = extrapolacion_richardson(A1, A2)
    return D_mejorada

def f_singularidad(x):
   
    print(f"   Derivada ({derivada_en_cm:.5f} °C/cm) * 100 cm/m = {derivada_en_m:.5f} °C/m")
    
    k = 3.5e-7
    rho = 1800
    C = 840
    
    q = - (k * rho * C) * (derivada_en_m)
    
    print(f"\nPaso 3: Cálculo del Flujo de Calor 'q'")
    print(f"   q = - ({k}) * ({rho}) * ({C}) * ({derivada_en_m:.5f})")
    print(f"   q = {q:.2f} W/m^2")
    
    return q

if name == "main":

    z0 = 0.0
    z1 = 1.25
    z2 = 3.75
    
    T0 = 10.0
    T1 = 12.0
    T2 = 13.5
    
    x = 0

    print(f"Datos: Z=[{z0}, {z1}, {z2}], T=[{T0}, {T1}, {T2}]")
    print(f"Punto a evaluar: z = {x}\n")

import numpy as np

def calcular_flujo_calor_libro(derivada_en_cm):

    derivada_en_m = derivada_en_cm * 100

    print(f"\nPaso 2: Conversión de Unidades")
    print(f"   Derivada ({derivada_en_cm:.5f} °C/cm) * 100 cm/m = {derivada_en_m:.5f} °C/m")

    k = 3.5e-7
    rho = 1800
    C = 840

    q = - (k * rho * C) * (derivada_en_m)

    print(f"\nPaso 3: Cálculo del Flujo de Calor 'q'")
    print(f"   q = - ({k}) * ({rho}) * ({C}) * ({derivada_en_m:.5f})")
    print(f"   q = {q:.2f} W/m^2")

    return q

if _name_ == "_main_":

    z0 = 0.0
    z1 = 1.25
    z2 = 3.75

    T0 = 10.0
    T1 = 12.0
    T2 = 13.5

    x = 0

    print(f"Datos: Z=[{z0}, {z1}, {z2}], T=[{T0}, {T1}, {T2}]")
    print(f"Punto a evaluar: z = {x}\n")

    termino_T0 = ( (2*x - z1 - z2) / ((z0 - z1) * (z0 - z2)) )
    termino_T1 = ( (2*x - z0 - z2) / ((z1 - z0) * (z1 - z2)) )
    termino_T2 = ( (2*x - z0 - z1) / ((z2 - z0) * (z2 - z1)) )

    print("Paso 1: Cálculo de la derivada f'(0)")
    print("   f'(0) = T2 * [Término de T0] + T1 * [Término de T1] + T0 * [Término de T2]")

    f_prima_libro = (T2 * termino_T0) + (T1 * termino_T1) + (T0 * termino_T2)

    print(f"   f'(0) = ({T2} * {termino_T0:.5f}) + ({T1} * {termino_T1:.5f}) + ({T0} * {termino_T2:.5f})")
    print(f"   f'(0) = ({-14.4}) + ({14.4}) + ({-1.33333})")
    print(f"   f'(0) = {f_prima_libro:.5f} °C/cm")

    resultado_final_q = calcular_flujo_calor_libro(f_prima_libro)

    print("\n=================================================")
    print(f"RESULTADO FINAL (del libro): {resultado_final_q:.2f} W/m^2")
    print("=================================================")
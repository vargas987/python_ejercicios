import numpy as np


def funcion(x):
	return 4 * x**(13/5) - 9 * x


def simpson_tercio(funcion, limite_inferior, limite_superior, num_subintervalos):
	h = (limite_superior - limite_inferior) / num_subintervalos
	puntos_x = np.linspace(limite_inferior, limite_superior, num_subintervalos + 1)
	puntos_y = funcion(puntos_x)
	XI0 = puntos_y[0] + puntos_y[-1]
	XI_par = np.sum(puntos_y[2:-1:2])
	XI_impar = np.sum(puntos_y[1::2])
	XI = h * (XI0 + 2 * XI_par + 4 * XI_impar) / 3
	return XI, h, puntos_x, puntos_y, XI0, XI_par, XI_impar


def valor_exacto(limite_inferior, limite_superior):
	parte1 = (10/9) * (limite_superior**(18/5) - limite_inferior**(18/5))
	parte2 = (9/2) * (limite_superior**2 - limite_inferior**2)
	return parte1 - parte2


def error_estimado_simpson(funcion, limite_inferior, limite_superior, num_subintervalos):
	delta = 1e-4
	x = np.arange(limite_inferior + 2*delta, limite_superior - 2*delta, delta)
	f = funcion
	f4 = (f(x-2*delta) - 4*f(x-delta) + 6*f(x) - 4*f(x+delta) + f(x+2*delta)) / (delta**4)
	max_f4 = np.max(np.abs(f4))
	h = (limite_superior - limite_inferior) / num_subintervalos
	est = (limite_superior - limite_inferior) * (h**4) * max_f4 / 180
	return est, max_f4


def main():
	A = 2.0
	B = 4.0
	n = 12
	print("="*80)
	print("MÉTODO DE SIMPSON 1/3 (compuesto) – Ejercicio con radicales")
	print("="*80)
	print(f"Intervalo: [A, B] = [{A}, {B}] | n = {n}")
	print("Función: f(x) = 4 x^(13/5) - 9 x\n")

	I_aprox, h, X, Y, XI0, XI_par, XI_impar = simpson_tercio(funcion, A, B, n)
	print(f"Paso h = (B-A)/n = ({B}-{A})/{n} = {h:.6f}")
	print(f"XI0 = f(x0)+f(xn) = {Y[0]:.6f} + {Y[-1]:.6f} = {XI0:.6f}")
	print(f"Suma pares   (i=2,4,...,n-2): {XI_par:.6f}")
	print(f"Suma impares (i=1,3,...,n-1): {XI_impar:.6f}")
	print(f"Integral ≈ h/3 * [XI0 + 2*pares + 4*impares] = {I_aprox:.6f}\n")

	I_exacto = valor_exacto(A, B)
	print(f"Valor exacto analítico: {I_exacto:.6f}")

	error_real = abs(I_exacto - I_aprox)
	print(f"Error real |exacto - aprox| = {error_real:.6f}")

	estimado, max_f4 = error_estimado_simpson(funcion, A, B, n)
	print(f"cota |f''''(x)| máxima (aprox numérica): {max_f4:.6f}")
	print(f"Error estimado (Simpson 1/3): {estimado:.10f}")

	print("\nTabla (x_i, f(x_i)):")
	for i, (xv, yv) in enumerate(zip(X, Y)):
		print(f"i={i:2d}  x={xv:7.4f}  f(x)={yv:12.6f}")


if __name__ == '__main__':
	main()

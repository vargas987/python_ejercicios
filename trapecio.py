import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

def f(x):
    return (np.sin(x) ** 2) * (np.cos(x) ** 3)

def f2(x):
    return 6 * (np.sin(x) ** 4) * np.cos(x) - 17 * (np.sin(x) ** 2) * (np.cos(x) ** 3) - 2 * np.sin(x) * (np.cos(x) ** 4)

def trapecio(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    s = y[0] + y[-1] + 2 * np.sum(y[1:-1])
    area = (h / 2) * s
    return area, x, y

def integral_exacta(a, b):
    return ((np.sin(b) ** 3) / 3 - (np.sin(b) ** 5) / 5) - ((np.sin(a) ** 3) / 3 - (np.sin(a) ** 5) / 5)

def error_estimado(a, b, n):
    X = np.linspace(a, b, 200)
    Y = f2(X)
    M = np.max(np.abs(Y))
    err = abs(((b - a) ** 3 * M) / (12 * n ** 2))
    return err

def g_trapecio_simple(f, a, b):
    fig, ax = plt.subplots(figsize=(8, 5))
    X = np.linspace(a, b, 300)
    Y = f(X)
    ax.plot(X, Y, 'b', linewidth=2)
    v = [(a, 0), (a, f(a)), (b, f(b)), (b, 0)]
    ax.add_patch(Polygon(v, alpha=0.3, color='orange', edgecolor='red'))
    ax.plot([a, b], [f(a), f(b)], 'r--')
    ax.plot([a, b], [f(a), f(b)], 'ro')
    ax.grid(True)
    ax.set_title('Trapecio Simple')
    plt.show()

def g_trapecio_compuesto(f, X, Y, a, b):
    fig, ax = plt.subplots(figsize=(10, 6))
    Xc = np.linspace(a, b, 400)
    Yc = f(Xc)
    ax.plot(Xc, Yc, 'b', linewidth=2)
    for i in range(len(X) - 1):
        v = [(X[i], 0), (X[i], Y[i]), (X[i + 1], Y[i + 1]), (X[i + 1], 0)]
        ax.add_patch(Polygon(v, alpha=0.4, color=plt.cm.viridis(i / len(X))))
    ax.plot(X, Y, 'ro')
    ax.grid(True)
    ax.set_title(f'Trapecio Compuesto (n={len(X) - 1})')
    plt.show()

def g_errores(e_real, e_est):
    fig, ax = plt.subplots()
    c = ['#FF6B6B', '#4ECDC4']
    ax.bar(['Error Real', 'Error Estimado'], [e_real, e_est], color=c, edgecolor='black')
    ax.set_title('Comparación de Errores')
    for i, v in enumerate([e_real, e_est]):
        ax.text(i, v, f'{v:.4e}', ha='center', va='bottom', fontweight='bold')
    plt.show()

def g_segunda_derivada(a, b):
    fig, ax = plt.subplots()
    X = np.linspace(a, b, 400)
    Y = f2(X)
    ax.plot(X, Y, 'b', linewidth=2)
    i = np.argmax(np.abs(Y))
    ax.plot(X[i], Y[i], 'ro')
    ax.set_title("Segunda Derivada f''(x)")
    ax.grid(True)
    plt.show()

def main():
    a = np.pi / 2
    b = 3 * np.pi / 2
    n = 12

    exacta = integral_exacta(a, b)
    aprox, X, Y = trapecio(f, a, b, n)
    e_real = abs(exacta - aprox)
    e_est = error_estimado(a, b, n)

    print("RESULTADOS")
    print("=" * 50)
    print(f"Valor exacto       = {exacta:.8f}")
    print(f"Valor aproximado   = {aprox:.8f}")
    print(f"Error real         = {e_real:.8e}")
    print(f"Error estimado     = {e_est:.8e}")
    print("=" * 50)

    g_trapecio_simple(f, a, b)
    g_trapecio_compuesto(f, X, Y, a, b)
    g_errores(e_real, e_est)
    g_segunda_derivada(a, b)

if __name__ == "__main__":
    main()

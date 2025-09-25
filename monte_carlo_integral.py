import random

try:
    from scipy import integrate as spi   # опційно
    HAVE_SCIPY = True
except Exception:
    HAVE_SCIPY = False

# 1) Функція та межі інтегрування
def f(x: float) -> float:
    return x**2

a, b = 0.0, 2.0

# 2) Метод Монте-Карло: середнє значення (mean value MC)
def mc_integral(f, a: float, b: float, n: int = 200_000, seed: int | None = 42) -> float:
    if seed is not None:
        random.seed(seed)
    s = 0.0
    for _ in range(n):
        x = a + (b - a) * random.random()
        s += f(x)
    return (b - a) * (s / n)

# 3) Аналітичне значення
def exact_integral_for_x2(a: float, b: float) -> float:
    # ∫ x^2 dx = x^3 / 3
    return (b**3 - a**3) / 3.0

if __name__ == "__main__":
    N = 200_000  # кількість випадкових точок (можна збільшувати)
    mc_val = mc_integral(f, a, b, n=N)
    exact = exact_integral_for_x2(a, b)  # = 8/3

    print(f"Метод Монте-Карло (N={N}):  {mc_val:.10f}")
    print(f"Аналітично:                {exact:.10f}")
    print(f"Абс. похибка:              {abs(mc_val - exact):.10f}")
    print(f"Відн. похибка:             {abs(mc_val - exact)/exact:.6%}")

    if HAVE_SCIPY:
        val_quad, err_quad = spi.quad(lambda x: x**2, a, b)
        print(f"scipy.integrate.quad:      {val_quad:.10f}  (оцінка похибки {err_quad:.2e})")

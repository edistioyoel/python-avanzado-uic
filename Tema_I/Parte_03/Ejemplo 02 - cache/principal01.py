# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo #2 - Fibonacci con y sin cache
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revisión: 24/04/2026
# =====================================================================================================================

import timeit
from functools import cache


@cache
def fibonacci_con_cache(n):
    if n < 2:
        return n
    return fibonacci_con_cache(n - 1) + fibonacci_con_cache(n - 2)

def fibonacci_sin_cache(n):
    if n < 2:
        return n
    return fibonacci_sin_cache(n - 1) + fibonacci_sin_cache(n - 2)

print("Ejemplo # 2 - Fibonacci con y sin cache\n")
print("El cálculo de Fibonacci es muy repetitivo. Usar @cache mejora mucho su rendimiento.\n")

numeros_fib = [5, 10, 15]
for n in numeros_fib:
    t_cache = timeit.timeit(f"fibonacci_con_cache({n})", setup="from __main__ import fibonacci_con_cache", number=1)
    t_sin_cache = timeit.timeit(f"fibonacci_sin_cache({n})", setup="from __main__ import fibonacci_sin_cache", number=1)
    print(f"Fibonacci de {n}:")
    print(f"  Con cache:     {t_cache:.6f} segundos")
    print(f"  Sin cache:     {t_sin_cache:.6f} segundos\n")

# El fin...

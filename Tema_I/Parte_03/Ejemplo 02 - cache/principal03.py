# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo #4 - Memoización compleja con objetos mutables (no recomendado directamente)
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
def calcular_algo(n):
    return [i for i in range(n)]


print("\nEjemplo # 4 - Uso de @cache en funciones simples\n")
print("La función 'calcular_algo' genera una lista de números. Usamos @cache para evitar recalcular.\n")

for n in [5, 10]:
    t = timeit.timeit(f"calcular_algo({n})", setup="from __main__ import calcular_algo", number=1)
    print(f"Tiempo con cache para calcular_algo({n}): {t:.6f} segundos\n")

# El fin...

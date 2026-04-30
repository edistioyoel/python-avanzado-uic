# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo #3 - Función personalizada con múltiples argumentos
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
def suma_cuadrados(a, b):
    return a**2 + b**2

print("Ejemplo # 3 - Uso de @cache en funciones con varios parámetros\n")
print("El decorador también funciona bien cuando la función tiene más de un argumento.\n")

# Probar varias veces con mismos valores
for i, j in [(1, 2), (3, 4), (1, 2)]:
    result = suma_cuadrados(i, j)
    print(f"suma_cuadrados({i}, {j}) = {result}")

# El fin...

# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

import timeit


# Versión recursiva
def factorial(n):
    return n * factorial(n - 1) if n else 1


# Versión iterativa
def factorial_iterativo(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# Programa principal
if __name__ == '__main__':

    print("\nEjemplo # 6 - usando el repeat")
    print()

    # Usando repeat() para obtener múltiples mediciones
    tiempos_recursivo = timeit.repeat(
        'factorial(10)',
        setup='from __main__ import factorial',
        number=1000,
        repeat=5
    )

    tiempos_iterativo = timeit.repeat(
        'factorial_iterativo(10)',
        setup='from __main__ import factorial_iterativo',
        number=1000,
        repeat=5
    )

    print("Tiempos recursivo:", [f"{t:.6f}" for t in tiempos_recursivo])
    print("Tiempos iterativo:", [f"{t:.6f}" for t in tiempos_iterativo])

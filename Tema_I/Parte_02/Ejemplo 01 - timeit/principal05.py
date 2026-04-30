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

    print("\nEjemplo # 5 - Comparación entre el factorial recursivo e iterativo")
    print()

    # Medición de tiempos
    numeros = [5, 10, 15]
    for n in numeros:
        # Recursivo
        tiempo_rec = timeit.timeit(f"factorial({n})",
                                   setup="from __main__ import factorial")

        # Iterativo
        tiempo_iter = timeit.timeit(f"factorial_iterativo({n})",
                                    setup="from __main__ import factorial_iterativo")

        print(f"n={n}: Recursivo={tiempo_rec:.6f}s, Iterativo={tiempo_iter:.6f}s")

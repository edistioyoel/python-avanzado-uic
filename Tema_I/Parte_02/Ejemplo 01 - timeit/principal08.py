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
    print("\nEjemplo # 7 - usando la clase Timer")
    print()

    # Usando la clase Timer
    timer_recursivo = timeit.Timer(
        'factorial(10)',
        setup='from __main__ import factorial'
    )

    timer_iterativo = timeit.Timer(
        'factorial_iterativo(10)',
        setup='from __main__ import factorial_iterativo'
    )

    # Medir múltiples veces
    tiempo_rec = timer_recursivo.timeit(number=1000)
    tiempo_iter = timer_iterativo.timeit(number=1000)

    print(f"Tiempo recursivo: {tiempo_rec:.6f}s")
    print(f"Tiempo iterativo: {tiempo_iter:.6f}s")

    # También se puede usar repeat() con Timer
    repeticiones = timer_recursivo.repeat(number=1000, repeat=3)
    print("Repeticiones recursivas:", [f"{t:.6f}" for t in repeticiones])

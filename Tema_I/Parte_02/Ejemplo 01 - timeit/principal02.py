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

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 2 - Midiendo el tiempo de una función...\n")
    print()

    # Forma 1: con list comprehension
    tiempo1 = timeit.timeit('[x**2 for x in range(100)]', number=10000)

    # Forma 2: con map y lambda
    tiempo2 = timeit.timeit('list(map(lambda x: x**2, range(100)))', number=10000)

    print("List comprehension:", tiempo1)
    print("Map + Lambda:", tiempo2)

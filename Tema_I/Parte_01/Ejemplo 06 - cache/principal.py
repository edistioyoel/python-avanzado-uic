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
from functools import cache


# Definiendo una función recursiva, se le aplica el decorador
@cache
def factorial_cc(n):
    return n * factorial_cc(n - 1) if n else 1


def factorial_sc(n):
    return n * factorial_sc(n - 1) if n else 1


# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion cache(f)...\n")
    print("Compare el tiempo de ejecucion de cada una de las llamadas a factorial.")
    print()
    # Valores para los que se quiere calcular el factorial con ambas funciones
    numeros = [1, 15, 5, 20, 0]

    try:
        for n in numeros:
            # llamada a la funcion con cache
            print(f"T(factorial_cc({n}))=",
                  f'''{timeit.timeit(f"factorial_cc({n})", 
                                     setup = "from __main__ import factorial_cc"):<.6f}''')
            # llamada a la funcion sin cache
            print(f"T(factorial_sc({n}))=",
                  f'''{timeit.timeit(f"factorial_sc({n})", 
                                     setup = "from __main__ import factorial_sc"):<.6f}''')

            print()
    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

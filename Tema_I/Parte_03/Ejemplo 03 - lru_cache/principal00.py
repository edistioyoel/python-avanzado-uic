# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 1. Demostración del uso de la función cache decorator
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
def factorial_con_cache(n):
    return n * factorial_con_cache(n - 1) if n else 1


def factorial_sin_cache(n):
    return n * factorial_sin_cache(n - 1) if n else 1


# Programa principal
if __name__ == '__main__':
    print("Ejemplo # 1 - Uso de la funcion cache(f)...\n")
    print("Compare el tiempo de ejecucion de cada una de las llamadas a factorial.")
    print("La diferencia es más clara con números mayores y múltiples ejecuciones.\n")

    # Usamos números más grandes para ver mejor la diferencia
    numeros = [25, 30, 35, 40]

    try:
        for n in numeros:
            # Llamada a la funcion con cache (múltiples veces para ver la mejora)
            tiempo_cache = timeit.timeit(
                f"factorial_con_cache({n})",
                setup="from __main__ import factorial_con_cache",
                number=5
            )

            # Llamada a la funcion sin cache (múltiples veces)
            tiempo_sin_cache = timeit.timeit(
                f"factorial_sin_cache({n})",
                setup="from __main__ import factorial_sin_cache",
                number=5
            )

            print(f"Factorial de {n} (5 ejecuciones):")
            print(f"  Con cache:     {tiempo_cache:.6f} segundos")
            print(f"  Sin cache:     {tiempo_sin_cache:.6f} segundos")
            print(f"  Mejora:        {((tiempo_sin_cache - tiempo_cache) / tiempo_sin_cache * 100):.1f}%")
            print()

    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

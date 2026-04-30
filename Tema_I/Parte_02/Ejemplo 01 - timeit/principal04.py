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

    print("\nEjemplo # 4 - Comparación de rendimiento entre listas y tuplas")
    print()

    # Crear datos de prueba
    mi_lista = list(range(1000))
    mi_tupla = tuple(range(1000))
    elemento_buscado = 999

    # Medir tiempo para búsqueda en lista
    tiempo_lista = timeit.timeit(
        lambda: elemento_buscado in mi_lista,
        number=100000
    )

    # Medir tiempo para búsqueda en tupla
    tiempo_tupla = timeit.timeit(
        lambda: elemento_buscado in mi_tupla,
        number=100000
    )

    print(f"Tiempo búsqueda en lista:  {tiempo_lista:.6f} segundos")
    print(f"Tiempo búsqueda en tupla:  {tiempo_tupla:.6f} segundos")

    # Medir tiempo para acceso por índice
    acceso_lista = timeit.timeit(
        lambda: mi_lista[999],
        number=1000000
    )

    acceso_tupla = timeit.timeit(
        lambda: mi_tupla[999],
        number=1000000
    )

    print(f"\nTiempo acceso lista [999]:  {acceso_lista:.6f} segundos")
    print(f"Tiempo acceso tupla [999]:  {acceso_tupla:.6f} segundos")

    # Comparar tiempos de creación
    tiempo_creacion_lista = timeit.timeit(
        lambda: list(range(1000)),
        number=10000
    )

    tiempo_creacion_tupla = timeit.timeit(
        lambda: tuple(range(1000)),
        number=10000
    )

    print(f"\nTiempo creación lista:  {tiempo_creacion_lista:.6f} segundos")
    print(f"Tiempo creación tupla:  {tiempo_creacion_tupla:.6f} segundos")


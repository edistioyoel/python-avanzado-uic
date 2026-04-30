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


def metodo_join(lista):
    return ''.join(lista)


def metodo_concatenacion(lista):
    resultado = ""
    for item in lista:
        resultado += item
    return resultado


# Programa principal
if __name__ == '__main__':
    print("Ejemplo # 3 - Comparación de métodos de concatenación")
    print()


    # Datos para pruebas
    lista_strings = ['Hola', ' ', 'mundo', ' ', 'desde', ' ', 'Python'] * 10

    # Medir tiempo con join
    tiempo_join = timeit.timeit(
        lambda: metodo_join(lista_strings),
        number=10000
    )

    # Medir tiempo con concatenación tradicional
    tiempo_concat = timeit.timeit(
        lambda: metodo_concatenacion(lista_strings),
        number=10000
    )

    print(f"Tiempo con 'join()': {tiempo_join:.6f} segundos")
    print(f"Tiempo con '+=' : {tiempo_concat:.6f} segundos")
    print(f"Join es {tiempo_concat / tiempo_join:.1f}x más rápido")

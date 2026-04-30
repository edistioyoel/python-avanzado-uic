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


def procesar_cadena_metodo1(texto):
    return texto.upper().replace('A', 'X')


def procesar_cadena_metodo2(texto):
    return ''.join(char.upper() if char != 'a' else 'X' for char in texto)


# Programa principal
if __name__ == '__main__':
    print("\nEjemplo # 7 - usando el repeat con funciones de cadena")
    print()

    # Usando repeat() para comparar métodos de tratamiento
    tiempos_metodo1 = timeit.repeat(
        'procesar_cadena_metodo1("hola mundo")',
        setup='from __main__ import procesar_cadena_metodo1',
        number=10000,
        repeat=3
    )

    tiempos_metodo2 = timeit.repeat(
        'procesar_cadena_metodo2("hola mundo")',
        setup='from __main__ import procesar_cadena_metodo2',
        number=10000,
        repeat=3
    )

    print("Método 1 tiempos:", [f"{t:.6f}" for t in tiempos_metodo1])
    print("Método 2 tiempos:", [f"{t:.6f}" for t in tiempos_metodo2])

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
    print("\nEjemplo # 7 - usando la clase Timer")
    print()

    # Usando la clase Timer con tratamiento de cadena
    timer_m1 = timeit.Timer(
        'procesar_cadena_metodo1("hola mundo")',
        setup='from __main__ import procesar_cadena_metodo1'
    )

    timer_m2 = timeit.Timer(
        'procesar_cadena_metodo2("hola mundo")',
        setup='from __main__ import procesar_cadena_metodo2'
    )

    # Medir tiempos
    tiempo_m1 = timer_m1.timeit(number=10000)
    tiempo_m2 = timer_m2.timeit(number=10000)

    print(f"Método 1 tiempo: {tiempo_m1:.6f}s")
    print(f"Método 2 tiempo: {tiempo_m2:.6f}s")

    # Comparar usando repeat
    repeticiones_m1 = timer_m1.repeat(number=10000, repeat=3)
    repeticiones_m2 = timer_m2.repeat(number=10000, repeat=3)

    print("Método 1 repeticiones:", [f"{t:.6f}" for t in repeticiones_m1])
    print("Método 2 repeticiones:", [f"{t:.6f}" for t in repeticiones_m2])


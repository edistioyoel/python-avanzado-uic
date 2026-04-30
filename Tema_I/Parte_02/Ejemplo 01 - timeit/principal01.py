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


# Definiendo una función recursiva
def factorial(n):
    return n * factorial(n - 1) if n else 1

# Función iterativa (para comparación)
def factorial_iterativo(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Midiendo el tiempo de una función...\n")
    print()
    # Valores para los que se quiere calcular el factorial con ambas funciones
    numeros = [ 1, 15, 5, 20, 0]

    try:
        # Ejemplo 1
        # llamando a la funcion factorial para todos los valores en numeros
        print("Primer ejemplo")
        for n in numeros:
            # Construyendo el fragmento a evaluar
            fragmento = ''
            # llamada a la funcion recursiva
            print(f"T(factorial({n}))=",
                  f'''{timeit.timeit(f"factorial({n})",
                                     setup="from __main__ import factorial"):<.6f}''')
        print()

        # Ejemplo 2
        # llamando a la funcion factorial para todos los valores en numeros
        # note como ahora se le pasa el contexto actual
        print("Segundo ejemplo")
        for n in numeros:
            # llamada a la funcion recursiva
            print(f"T(factorial({n}))=",
                  f'''{timeit.timeit(f"factorial({n})",
                                     globals=globals()):<.6f}''')
        print()

        # Ejemplo 3
        # analizando cuanto tiempo se demora buscar un caracter en una cadena
        print("Tercer ejemplo")
        cadena = "sample string"
        caracter = "g"
        print("T(char in text) = ",
              f"""{timeit.timeit('char in text', setup=f'text = "{cadena}"; char = "{caracter};"'):<.6f}""")

    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

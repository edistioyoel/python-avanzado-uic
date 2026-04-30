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

# Definiendo una función recursiva
def factorial(n):
    # Variables locales a la llamada del factorial
    k = t = n

    # ---------------------------------------------------------------
    locals_ = locals().copy()
    # Iterando
    print(f"Factorial({n}) tiene las siguientes variables locales")
    for k, v in locals_.items():
        # Mostrando la llave y el valor asociado
        print(f"locals[{k}] = {v}")
    print()
    # ---------------------------------------------------------------

    # Llamada recursiva
    return n * factorial(n - 1) if n else 1


n = 0

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 2.0 - Uso de la funcion locals()...\n")
    print()

    # Valores para los que se quiere calcular el factorial con ambas funciones
    numeros = [1, 15, 5, 20, 0]

    try:
        print("Contenido de locals()")

        # Declarando una variable en el modulo actual
        # equivalente a hacer j = 10
        locals()['j'] = 10

        # Llamando a la función locals() y haciendo una copia
        # para ver que tiene en este momento
        locals_ = locals().copy()

        # No se puede iterar directamente sobre locals porque
        # la instruccion for lo cambia, y se produce un error
        # consecuencia de la modificacion del diccionario

        # Iterando
        for k, v in locals_.items():
            # Mostrando la llave y el valor asociado
            print(f"locals[{k}] = {v}")

        print()

        # llamando al factorial para ver sus variables locales
        print(factorial(1))

        print()

    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

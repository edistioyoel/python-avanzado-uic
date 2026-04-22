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

# Definiendo una función recursiva, se le aplica el decorador
def factorial(n):
    return n * factorial(n - 1) if n else 1

n = 0

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion globals()...\n")
    print()

    # Valores para los que se quiere calcular el factorial con ambas funciones
    numeros = [1, 15, 5, 20, 0]

    try:
        print("Contenido de globals()")

        # Declarando una variable en el modulo actual
        # equivalente a hacer j = 10
        globals()['j'] = 10

        # Llamando a la función globals() y haciendo una copia
        # para ver que tiene en este momento
        globals_ = globals().copy()

        # No se puede iterar directamente sobre globals porque
        # la instruccion for lo cambia, y se produce un error
        # consecuencia de la modificacion del diccionario

        # Iterando
        for k, v in globals_.items():
            # Mostrando la llave y el valor asociado
            print(f"globals[{k}] = {v}")

        print()
    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

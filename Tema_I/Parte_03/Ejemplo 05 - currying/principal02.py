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

# Módulos necesarios
from functools import partial

from inspect import signature


# Decorador que connvierte una función con multiples argumentos
# en una función de argumento unico
def curry(funcion):
    def inner(arg):
        # mientras la longitud de los argumentos sea diuferente de uno
        # se cnstruye una funcion parcial
        if len(signature(funcion).parameters) == 1:
            # Caso base, la primera llamada, la que procesa todos los
            # argumentos, pero desde la perspectiva de una función de argumento unico
            return funcion(arg)
        # Construcción de una funcion parcial
        return curry(partial(funcion, arg))

    return inner


@curry
def f(x, y, z):
    return x * y * z


if __name__ == '__main__':
    print("Ejemplo # 08.01 - Currying\n")

    # Llamada a la función currificada
    print(f"{f(10)(2)(2) = }")

    # Mostrando las funciones
    print("Función 'currificada'\n")
    print(f"{f = }")
    print(f"{f(10) = }")
    print(f"{f(10)(2) = }")
    print(f"{f(10)(2)(2) = }")
    print()

    # print(f"{f() = }")
    # print(f"{f(1)() = }")
    # print(f"{f(1)(1)() = }")
    # print(f"{f(1)(1)(1)() = }")

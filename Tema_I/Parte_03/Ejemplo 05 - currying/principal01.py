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

# una función que toma tres valores y los suma
def f(x, y, z):
    return x + y + z


# Esta funcion solo toma 1 argumento, pero sus
# funciones interiores tambien toman 1 argumento
def g(x):
    def h(y):
        def i(z):
            return x + y + z

        return i

    return h


if __name__ == '__main__':
    print("Ejemplo # 08.00 - Currying manual\n")

    # Llamada a la función normal
    print(f"{f(10, 2, 2) = }\n")

    # Llamada a la función que solo recibe un argumento
    print("Función 'currificada'\n")
    print(f"{g = }")
    print(f"{g(10) = }")
    print(f"{g(10)(2) = }")
    print(f"{g(10)(2)(2) = }")
    print()

    # print(f"{g() = }")
    # print(f"{g(1)() = }")
    # print(f"{g(1)(1)() = }")
    # print(f"{g(1)(1)(1)() = }")


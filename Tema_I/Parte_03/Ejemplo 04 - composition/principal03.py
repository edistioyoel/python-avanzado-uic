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
from functools import reduce


# Cuadrado
def f(x):
    print("f(x)")
    return x ** 2


# Sumando 5
def g(x):
    print("g(x)")
    return x + 5


# Dividiendo entre 3
def h(x):
    print("h(x)")
    return x / 3


def compose(f, g):
    return lambda x: f(g(x))


def compose_many(*functions):
    return lambda x: reduce(
        lambda acc, f: f(acc),
        reversed(functions),
        x
    )


mi_funcion = compose_many(f, g, h)

if __name__ == '__main__':
    print("Ejemplo # 2 - Composición de funciones")
    print()

    print(f"{type(mi_funcion)=}")
    print()

    print(f"{mi_funcion(3)=}")  # Resultado: 14

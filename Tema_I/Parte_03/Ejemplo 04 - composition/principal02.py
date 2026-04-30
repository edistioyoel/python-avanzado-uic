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


def cuadrado(x):
    return x ** 2


def sumar_5(x):
    return x + 5


def compose(f, g):
    return lambda x: f(g(x))


# ---------------------------------------------------------------------------------------------------------------------
# Note que aqui se esta elaborando una nueva funcion y no el resultado de la llamada a la funcion, que es la diferencia
# con el ejemplo anterior.
# ---------------------------------------------------------------------------------------------------------------------

f_comp = compose(sumar_5, cuadrado)

if __name__ == '__main__':
    print("Ejemplo # 2 - Composición de funciones")
    print()

    print(f"{type(f_comp)=}")
    print()

    print(f"{f_comp(3)=}")  # Resultado: 14

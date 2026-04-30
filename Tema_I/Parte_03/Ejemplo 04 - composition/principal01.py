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


if __name__ == '__main__':
    print("Ejemplo # 1 - Composicion manual de funciones")
    print()

    # Anidación directa
    resultado = sumar_5(cuadrado(3))  # Resultado: 14

    print(f"{resultado=}")

    resultado = cuadrado(sumar_5(3))  # Resultado: 14

    print(f"{resultado=}")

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

class A:
    def __init__(self, a, **kwargs):
        print("A", a, kwargs)
        super().__init__(**kwargs)


class B(A):
    def __init__(self, b, **kwargs):
        print("B", b, kwargs)
        super().__init__(**kwargs)


class C(A):
    def __init__(self, c, **kwargs):
        print("C", c, kwargs)
        super().__init__(**kwargs)


class D(B, C):
    def __init__(self, d, **kwargs):
        print("D", d, kwargs)
        super().__init__(**kwargs)


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 05 - Herencia ...")
    print()

    try:
        objeto = D(a=1, b=2, c=3, d=4)
    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

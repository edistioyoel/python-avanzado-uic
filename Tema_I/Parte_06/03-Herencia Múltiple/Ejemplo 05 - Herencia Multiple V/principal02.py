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

class A(object):
    def __init__(self):
        print("Entering A")
        super(A, self).__init__()
        print("Leaving A")


class B(object):
    def __init__(self):
        print("Entering B")
        super(B, self).__init__()
        print("Leaving B")


class C(A, B):
    def __init__(self):
        print("Entering C")

        # -------------------------------------------------------------------------
        # Esto no se debe hacer,
        # quite los comentarios y observe que el __init__ de B se llama dos veces
        # comente la linea 44
        # A.__init__(self)
        # B.__init__(self)
        # -------------------------------------------------------------------------

        # Esto es lo que se debe hacer, B.__init__ se llama una unica vez
        super(C, self).__init__()

        # Si se comenta la linea anterior NO SE LLAMAN LAS FUNCIONES
        # de inicialización de la o las clases base
        print("Leaving C")


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 05 - Herencia ...")
    print()

    try:
        objeto = C()
    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

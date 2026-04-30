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

# Invertir un slice de una cadena de caracteres
def reverse_slice( text : str, start: int, end: int) -> str:
    return text[start:end][::-1]

if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 02 - Anotaciones Referencia hacia adelante...")
    print()

    try:

        class A:
            def crea_b(self) -> 'B':
                b = B()
                return b

        class B:
            @staticmethod
            def f(self):
                return None

        a = A()

        a.crea_b()
        #
        print(A.crea_b.__annotations__)

    except Exception as e:
        print("Excepción: ", e)

# El fin...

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

# Declarando algunos elementos para jugar con su tipo

# una función
def f(x):
    return x


# una función lambda
g = lambda x: x


# una clase
class Punto:

    def __init__(self, x, y):
        self.x = x
        self.y = y


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 01 - Uso de type...")
    print()

    try:

        p = Punto(3, 2)

        print("Usando type para conocer el tipo de algo...")
        print(f'{type(2) = }')
        print(f'{type("abc") = }')
        print(f'{type([1, 2, 3]) = }')
        print(f'{type(print) = }')
        print(f'{type(f) = }')
        print(f'{type(g) = }')
        print(f'{type(p) = }')
        print()

        # Ahora se usa para conocer el tipo de un "tipo"
        print("Usando el type con algunos tipos...")
        print(f'{type(int) = }')
        print(f'{type(list) = }')
        print(f'{type(set) = }')
        print(f'{type(Punto) = }')
        print()

        # Inspeccionando el type de int
        print("Inspeccionando a type(int)")
        t = type(int)
        print(f"{t = }")
        print(f"{t.__name__ = }")
        print(t.__doc__)
        for k, v in t.__dict__.items():
            print(f"{k} : {v}")
        print()

        # Ahora se inspecciona al tipo "int"
        print("Inspeccionando a int, como tipo")
        t = int
        print(f"{t = }")
        print(f"{t.__name__ = }")
        print(t.__doc__)
        for k, v in t.__dict__.items():
            print(f"{k} : {v}")
        print()

        # Que pasara con el type(type)
        print(f"{type(type) = }")
        print()

        # y con el tipo base de todos en el mundo Python?
        print(f"{type(object) = }")
        print()

    except Exception as e:
        print("Excepción: ", e)

# El fin...

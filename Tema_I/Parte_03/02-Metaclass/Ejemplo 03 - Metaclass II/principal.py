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


# Creando una metaclase
class MiMetaClase(type):
    def __init__(cls, name, bases, dict):
        type.__init__(cls, name, bases, dict)
        cls.x = 1

# Ahora se usa la metaclase anterior para construir una clase
class UnaClase(metaclass=MiMetaClase):

    def __init__(self, y=0, z=0):
      self.y = y
      self.z = z


# El programa principal...
if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 03 - Heredando de una metaclase...")
    print()

    try:

        # Mostrando sus características...
        print(type(UnaClase))
        print(f'{UnaClase.__name__ = }  ')
        print(f'{UnaClase.__bases__ = }')
        print(f'{UnaClase.__dict__ = }')
        print()

        # Creando un objeto de la nueva clase
        a = UnaClase(1,1)
        print(f"{a = }")
        print(f"{type(a) = }")
        print(f"{a.x = }")
        print(f"{a.y = }")
        print(f"{a.z = }")


    except Exception as e:
        print("Excepción: ", e)

# El fin...

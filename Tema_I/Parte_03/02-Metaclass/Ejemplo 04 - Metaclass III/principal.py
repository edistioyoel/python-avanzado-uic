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

# Creando una metaclase que solo va a permitir una instancia
class SingletonType(type):

    def __init__(cls, name, bases, dict):
        type.__init__(cls, name, bases, dict)
        cls.x = 1

    def __call__(cls, *args, **kwargs):
        try:
            return cls.__instancia_unica
        except AttributeError:
            cls.__instancia_unica = super(SingletonType, cls).__call__(*args, **kwargs)
        return cls.__instancia_unica

# Ahora se usa la metaclase anterior para construir una clase
class UnaClaseConUnObjeto(metaclass=SingletonType):

    def __init__(self, y=0, z=0):
      self.y = y
      self.z = z


# El programa principal...
if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 04 - Una metaclase útil...")
    print()

    try:

        # Mostrando sus características...
        print(type(UnaClaseConUnObjeto))
        print(f'{UnaClaseConUnObjeto.__name__ = }  ')
        print(f'{UnaClaseConUnObjeto.__bases__ = }')
        print(f'{UnaClaseConUnObjeto.__dict__ = }')
        print()

        # Creando un objeto de la nueva clase
        a = UnaClaseConUnObjeto(1,1)
        print(f"{a = }")
        print(f"{type(a) = }")
        print(f"{a.x = }")
        print(f"{a.y = }")
        print(f"{a.z = }")
        print()

        b = UnaClaseConUnObjeto(1, 1)
        print(f"{b = }")
        print(f"{type(b) = }")
        b.x, b.y, b.z = 50, 50, 50
        print(f"{b.x = }")
        print(f"{b.y = }")
        print(f"{b.z = }")
        print()

        print(f"{a.x = }")
        print(f"{a.y = }")
        print(f"{a.z = }")
        print()

        c = UnaClaseConUnObjeto()
        print(f"{c.x = }")
        print(f"{c.y = }")
        print(f"{c.z = }")
        print()

    except Exception as e:
        print("Excepción: ", e)

# El fin...

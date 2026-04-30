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


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 02 - Mi primera metaclase...")
    print()

    try:

        # Ahora se hace lo mismo pero usando la metaclase...
        MiClaseNueva = MiMetaClase('MiClaseNueva', (), dict(otro_x=100))

        # Mostrando sus características...
        print(type(MiClaseNueva))
        print(MiClaseNueva.__name__)
        print(MiClaseNueva.__bases__)
        print(MiClaseNueva.__dict__)
        print()

        # Creando un objeto de la nueva clase
        a = MiClaseNueva()
        print(f"{a = }")
        print(f"{type(a) = }")
        print(f"{a.x = }")
        print(f"{a.otro_x = }")
        # Adiciono un nuevo atributo al objeto
        a.y = 2
        print(f"{a.y = }")

        # Adiconando un nuevo atrubuto pero a la clase...
        MiClaseNueva.y = 3
        print(MiClaseNueva.__dict__)

        # Creando un nuevo objeto de la clase modificada
        b = MiClaseNueva()
        print(f"{b = }")
        print(f"{type(b) = }")
        print(f"{b.x = }")
        print(f"{b.y = }")
        print()

        # Creando otro tipo de datos...
        MiClaseNueva_Hijo = type('Hijo_MiClaseNueva', (MiClaseNueva,),
                                 dict(y=0, z=0))
        # Mostrando sus características...
        print(f'{type(MiClaseNueva_Hijo)}')
        print(f'{MiClaseNueva_Hijo.__name__}')
        print(f'{MiClaseNueva_Hijo.__bases__}')
        print(f'{MiClaseNueva_Hijo.__dict__}')
        print()

        c = MiClaseNueva_Hijo()
        print(f"{c = }")
        print(f"{type(c) = }")
        print(f"{c.x = }")
        print(f"{c.y = }")
        print(f"{c.z = }")
        print()

    except Exception as e:
        print("Excepción: ", e)

# El fin...

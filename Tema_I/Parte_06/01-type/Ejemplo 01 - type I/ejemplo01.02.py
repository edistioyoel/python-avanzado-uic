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

if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 02 - Uso de type para construir una clase...")
    print()

    try:

        print("Usando type para construir una nueva clase dinámicamente...")

        # Ahora type es usado con tres argumentos...
        MiClaseNueva = type('MiClaseNueva', (), dict(x=1))
        # Mostrando sus características...
        print(f"{type(MiClaseNueva) = }")
        print(f"{MiClaseNueva.__name__ = }")
        print(f"{MiClaseNueva.__base__ = }")
        print(f"{MiClaseNueva.__bases__ = }")
        print(f"{MiClaseNueva.__dict__  = }")
        print(f"{MiClaseNueva.__qualname__ = }")
        print()

        # Creando un objeto de la nueva clase
        print("Creando un objeto de la clase nueva")
        a = MiClaseNueva()
        print(f"{a = }")
        print(f"{type(a) = }")
        print(f"{a.x = }")
        print()

        # Adiciono un nuevo atributo al objeto
        print("Adicionando un nuevo atributo al objeto recien creado")
        a.y = 2
        print(f"{a.y = }")
        print()

        # Adiconando un nuevo atributo pero a la clase...
        print("Adicionando un nuevo atributo a la clase del objeto recien creado")
        MiClaseNueva.y = 3
        print(MiClaseNueva.__dict__)
        print()

        # Creando un nuevo objeto de la clase modificada
        print("Creando un objeto despues de modificar la clase")
        b = MiClaseNueva()
        print(f"{b = }")
        print(f"{type(b) = }")
        print(f"{b.x = }")
        print(f"{b.y = }")
        print()

        # Creando otro tipo de datos...
        # La nueva clase hereda de la clase creada anteriormente
        MiClaseNueva_Hijo = type('Hijo_MiClaseNueva', (MiClaseNueva,),
                                 dict(y=0, z=0))
        # Mostrando sus características...
        print(f'{type(MiClaseNueva_Hijo)}')
        print(f'{MiClaseNueva_Hijo.__name__ = }')
        print(f'{MiClaseNueva_Hijo.__base__ = }')
        print(f'{MiClaseNueva_Hijo.__bases__ = }')
        print(f'{MiClaseNueva_Hijo.__dict__ = }')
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

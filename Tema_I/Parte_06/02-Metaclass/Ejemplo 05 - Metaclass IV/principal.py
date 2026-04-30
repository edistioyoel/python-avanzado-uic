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


# Creando una metaclase que adiciona un atributo de clase
class MetaClaseAutor(type):

    def __new__(cls, name, parents, dct):
        dct['_autor'] = 'Pepe el cojo'
        dct['x'] = 0
        return super(MetaClaseAutor, cls).__new__(cls, name, parents, dct)


# Unba metaclase que habla...
class VerboseMetaclass(type):
    def __new__(cls, class_name, class_parents, class_dict):
        print("Creando la clase ", class_name)
        new_class = super().__new__(cls, class_name, class_parents, class_dict)
        return new_class


# Ahora se usa la metaclase anterior para construir una clase
class UnaClaseConAutor(metaclass=MetaClaseAutor):

    def __init__(self, y=0, z=0):
      self.y = y
      self.z = z


# El programa principal...
if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 05 - Uso de una metaclase para adicionar un atributo...")
    print()

    try:

        # Mostrando sus características...
        print(type(UnaClaseConAutor))
        print(f'{UnaClaseConAutor.__name__ = }  ')
        print(f'{UnaClaseConAutor.__bases__ = }')
        print(f'{UnaClaseConAutor.__dict__ = }')
        print()

        # Creando un objeto de la nueva clase
        a = UnaClaseConAutor(1,1)
        print(f"{a = }")
        print(f"{type(a) = }")
        print(f"{a._autor = }")
        print(f"{a.x = }")
        print(f"{a.y = }")
        print(f"{a.z = }")
        print()

        # print(type(UnaClaseConAutor_Habla))
        # print(f'{UnaClaseConAutor_Habla.__name__ = }  ')
        # print(f'{UnaClaseConAutor_Habla.__bases__ = }')
        # print(f'{UnaClaseConAutor_Habla.__dict__ = }')
        # print()
        #
        # aa = UnaClaseConAutor_Habla()
        # print(f"{aa = }")
        # print(f"{type(aa) = }")
        # print(f"{aa._autor = }")
        # print(f"{aa.x = }")
        # print(f"{aa.y = }")
        # print(f"{aa.z = }")
        # print()

    except Exception as e:
        print("Excepción: ", e)

# El fin...

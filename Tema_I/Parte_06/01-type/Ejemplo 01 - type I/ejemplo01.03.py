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

# lista_de_atributos, con su tipo
atributos = [('nombre', str), ('edad', int), ('hijos', list)]


# Función que construye una clase a partir de recibir los atributos
def construye_clase(nombre, atributos):
    tipo = type(
        # Nombre que se le va a dar a la clase
        nombre,
        # Clases de las que hereda
        tuple(),
        # Atributos con sus valores iniciales
        {n: t() for n, t in atributos},

    )
    tipo.__doc__ = f"Clase {nombre}"
    return tipo


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 02 - Uso de type para construir una clase...")
    print()

    try:

        print("Usando type para construir una nueva clase dinámicamente...\n")

        # Construyendo una nueva clase, se personaliza un poco
        mi_clase = construye_clase('Persona', atributos)

        # Mostrando la información de mi clase
        print("Información sobre la clase")
        print(mi_clase)
        print(mi_clase.__name__)
        print(mi_clase.__module__)
        print(mi_clase.__qualname__)
        print(mi_clase.__doc__)
        print(mi_clase.__base__)
        print(mi_clase.__bases__)
        print()

        # Creando un objeto de mi clase
        print("Creando un objeto de la clase y mostrando sus valores")
        p = mi_clase()
        print(f"{p.nombre = }")
        print(f"{p.edad = }")
        print(f"{p.hijos = }")
        print()

        print("Modificando los valores iniciales del objeto\n")
        p.nombre = "Yoel"
        p.edad = 25
        p.hijos.extend(["yacusaidita", "yelizandra", "tomatin"])

        print("Mostrando los valores actuales del objeto")
        print(f"{p.nombre = }")
        print(f"{p.edad = }")
        print(f"{p.hijos = }")
        print()

    except Exception as e:
        print("Excepción: ", e)

# El fin...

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

# importando el módulo para el trabajo con clases y métodos abstractos
import abc


# Creando la clase vehiculo
class Vehiculo(metaclass=abc.ABCMeta):

    def __init__(self):
        pass

    def quien_soy(self):
        print("Soy un vehiculo")

    def de_quien_heredo(self):
        print(type(self).__bases__)


# Automovil...
class Automovil(Vehiculo):

    def __init__(self):
        super().__init__()

    def quien_soy(self):
        print("Soy un automovil")

    def correr(self):
        print("Yo puedo correr")


# Helicoptero...
class Helicoptero(Vehiculo):

    def __init__(self):
        super().__init__()

    def quien_soy(self):
        print("Soy un Helicoptero")

    def volar(self):
        print("Yo puedo volar")


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 01 - Herencia ...")
    print()

    try:

        # Creando un auto
        print("Creando un automovil...")
        auto = Automovil()
        auto.quien_soy()
        auto.de_quien_heredo()
        auto.correr()
        print()

        # Creando un helicoptero
        print("Creando un helicoptero...")
        heli = Helicoptero()
        heli.quien_soy()
        heli.de_quien_heredo()
        heli.volar()


    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

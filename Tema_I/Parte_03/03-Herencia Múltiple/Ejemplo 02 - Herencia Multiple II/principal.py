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

import abc


# Creando la clase vehiculo
class Vehiculo(metaclass=abc.ABCMeta):

    def __init__(self):
        print(' inicializando un vehiculo')

    def quien_soy(self):
        print("Soy un vehiculo")

    def de_quien_heredo(self):
        print(type(self).__bases__)


# Automovil...
class Automovil(Vehiculo):

    def __init__(self):
        # Llamando a la función de inicializacion de mi padre
        super().__init__()
        # Haciendo mi inicialización
        print(' inicializando un automovil')

    def quien_soy(self):
        print("Soy un automovil")

    def correr(self):
        print("Yo puedo correr")


# Helicoptero...
class Helicoptero(Vehiculo):

    def __init__(self):
        # Llamando a la función de inicializacion de mi padre
        super().__init__()
        # Haciendo mi inicialización
        print(' inicializando un helicoptero')

    def quien_soy(self):
        print("Soy un Helicoptero")

    def volar(self):
        print("Yo puedo volar")


class Batimovil(Automovil, Helicoptero):

    def __init__(self):
        # Llamando a las funciones de inicialización de mis padres
        super(Automovil).__init__()
        super(Helicoptero).__init__()
        # Haciendo mi inicialización
        print(' inicializando un batimovil')


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 02 - Herencia ...")
    print()

    try:

        # Creando un auto
        print("Creando un automovil...")
        auto = Automovil()
        auto.quien_soy()
        auto.de_quien_heredo()
        auto.correr()
        # auto.volar()
        print()

        # Creando un helicoptero
        print("Creando un helicoptero...")
        heli = Helicoptero()
        heli.quien_soy()
        heli.de_quien_heredo()
        heli.volar()
        # heli.correr()
        print()

        # Ahora soy Batman
        print("Creando un Batimovil")
        bati = Batimovil()
        bati.quien_soy()
        bati.de_quien_heredo()
        bati.volar()
        bati.correr()
        print()


    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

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
        print('inicializando un vehiculo')

    def quien_soy(self):
        print("Soy un vehiculo")

    def de_quien_heredo(self):
        print('(' + ', '.join(c.__name__ for c in type(self).__bases__) + ')')

    @abc.abstractmethod
    def arrancar(self):
        pass


# Automovil...
class Automovil(Vehiculo):

    def __init__(self):
        # Llamando a la función de inicializacion de mi padre
        super().__init__()
        # Haciendo mi inicialización
        print('inicializando un automovil')

    def quien_soy(self):
        print("Soy un automovil")

    def correr(self):
        print("Yo puedo correr")

    def arrancar(self):
        print("Arrancando el auto")


# Helicoptero...
class Helicoptero(Vehiculo):

    def __init__(self):
        # Llamando a la función de inicializacion de mi padre
        super().__init__()
        # Haciendo mi inicialización
        print('inicializando un helicoptero')

    def quien_soy(self):
        print("Soy un Helicoptero")

    def volar(self):
        print("Yo puedo volar")

    def arrancar(self):
        print("Arrancando el helicoptero")


class Batimovil(Automovil, Helicoptero):

    def __init__(self):
        # Llamando a las funciones de inicialización de mis padres
        super().__init__()
        # Haciendo mi inicialización
        print('inicializando un batimovil')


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
        print('MRO:', '(' + ', '.join(c.__name__ for c in type(auto).__mro__) + ')')
        auto.arrancar()
        auto.correr()
        print()

        # Creando un helicoptero
        print("Creando un helicoptero...")
        heli = Helicoptero()
        heli.quien_soy()
        heli.de_quien_heredo()
        print('MRO:', '(' + ', '.join(c.__name__ for c in type(heli).__mro__) + ')')
        heli.arrancar()
        heli.volar()
        print()

        # Ahora soy Batman
        print("Creando un Batimovil")
        bati = Batimovil()
        bati.quien_soy()
        bati.de_quien_heredo()
        print('MRO:', '(' + ', '.join(c.__name__ for c in type(bati).__mro__) + ')')
        bati.arrancar()
        print()


    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

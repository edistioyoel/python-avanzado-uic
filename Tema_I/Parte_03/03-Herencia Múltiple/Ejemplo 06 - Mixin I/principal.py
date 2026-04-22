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

    def __init__(self, combustible, **kwargs):
        print('\ninicializando un vehiculo')
        self.combustible = combustible
        # Imprimiendo los argumentos nombrados
        print(kwargs)

    def quien_soy(self):
        print("Soy un vehiculo")

    def de_quien_heredo(self):
        print('(' + ', '.join(c.__name__ for c in type(self).__bases__) + ')')

    @abc.abstractmethod
    def arrancar(self):
        pass

    @abc.abstractmethod
    def parar(self):
        pass


# Automovil...
class Automovil(Vehiculo):

    def __init__(self,
                 combustible='gasolina especial',
                 hibrido=False, **kwargs):
        # Haciendo mi inicialización
        print('\ninicializando un automovil')
        # Imprimiendo los argumentos nombrados
        print(kwargs)
        # Llamando a la función de inicializacion de mi padre
        super().__init__(combustible=combustible, **kwargs)
        self.hibrido = hibrido

    def quien_soy(self):
        print("Soy un automovil")

    def correr(self):
        print("Yo puedo correr")

    def arrancar(self):
        print("Arrancando el auto")

    def parar(self):
        print("Deteniendo el auto")


# Helicoptero...
class Helicoptero(Vehiculo):

    def __init__(self, **kwargs):
        # Haciendo mi inicialización
        print('\ninicializando un helicoptero')
        # Imprimiendo los argumentos nombrados
        print(kwargs)
        # Llamando a la función de inicializacion de mi padre
        super().__init__(**kwargs)
        # el combustible del helicoptero
        if 'combustible_heli' in kwargs:
            self.combustible_heli = kwargs['combustible_heli']
        else:
            self.combustible_heli = self.combustible

    def quien_soy(self):
        print("Soy un Helicoptero")

    def volar(self):
        print("Yo puedo volar")

    def arrancar(self):
        print("Arrancando el helicoptero")

    def parar(self):
        print("Deteniendo el helicoptero")


class MixinArma(metaclass=abc.ABCMeta):

    def cargar_arma(self, disparos=10):
        print("Cargando el arma")
        self.disparos = disparos
        print(f"El arma tiene {self.disparos}"
              f" disparos disponibles.")

    def disparar(self):
        try:
            if self.disparos:
                print("Disparando...")
                self.disparos -= 1
                print(f"Quedan {self.disparos} disparos.")
            else:
                print("Cargador vacío")
        except Exception as e:
            self.cargar_arma(0)
            self.disparar()


class Batimovil(Automovil, Helicoptero, MixinArma):

    def __init__(self, combustible, hibrido, **kwargs):
        # Haciendo mi inicialización
        print('\ninicializando un batimovil')
        # Imprimiendo los argumentos nombrados
        kwargs |= {'combustible': combustible, 'hibrido': hibrido}
        print(kwargs)
        # Llamando a las funciones de inicialización de mis padres
        super().__init__(**kwargs)
        # inicializando el modo por defecto
        self.modo = 'auto'
        self.clase = Automovil
        # Definiendo el modo actual
        self.cambiar_a('auto')
        # Cargar el arma
        self.cargar_arma()

    # Cambiar de un modo a otro
    def cambiar_a(self, modo):
        # el modo recibido es diferente al modo actual
        if modo != self.modo:
            # Paro el modo actual
            self.parar()
            # Cambio de modo
            match modo:
                case 'auto':
                    self.clase = Automovil
                    self.modo = modo
                case 'heli':
                    self.clase = Helicoptero
                    self.modo = modo
                case _:
                    raise Exception('Modo inexistente')
            # Arrancar
            self.arrancar()

    # La llamada al metodo parar de la clase de la que soy actualmente
    def arrancar(self):
        self.clase.arrancar(self)

    # La llamada al metodo parar de la clase de la que soy actualmente
    def parar(self):
        self.clase.parar(self)


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 01 - Herencia ...")
    print()

    try:
        # Ahora soy Batman
        print("Creando un Batimovil")
        bati = Batimovil(combustible='diesel', hibrido=True, combustible_heli='gasolina avión')
        print()

        print("Mostrando mis propiedades")
        bati.quien_soy()
        bati.de_quien_heredo()
        print()

        print("La lista de busqueda para la resolución")
        print('MRO:', '(' + ', '.join(c.__name__ for c in type(bati).__mro__) + ')')
        print()

        print("Mostrando las propiedades")
        print("Combustible principal = ", bati.combustible)
        print("Combustible del helicoptero = ", bati.combustible_heli)
        print("Soy hibrido = ", bati.hibrido)
        print("Actualmente soy un ", bati.clase.__name__)
        print()

        print("Arrancando el batimovil")
        bati.arrancar()
        print()

        # Disparando
        bati.disparar()
        print()

        print("Cambiando a helicoptero")
        bati.cambiar_a('heli')
        print("Actualmente soy un ", bati.clase.__name__)
        print()

        # Disparando
        bati.disparar()
        print()


    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

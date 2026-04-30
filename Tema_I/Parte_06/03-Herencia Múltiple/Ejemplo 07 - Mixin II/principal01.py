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


# Devuelve la representacion del objeto como un diccionario...
class AsDictionaryMixin:

    def to_dict(self):
        return {
            prop: self._represent(value)
            for prop, value in self.__dict__.items()
            if not self._is_internal(prop)
        }

    def _represent(self, value):
        if isinstance(value, object):
            if hasattr(value, 'to_dict'):
                return value.to_dict()
            else:
                return str(value)
        else:
            return value

    def _is_internal(self, prop):
        return prop.startswith('_')


class DeQuienHeredoMixin:

    def de_quien_heredo(self):
        return '(' + ', '.join(c.__name__ for c in type(self).__bases__) + ')'

    def mi_mro(self):
        return '(' + ', '.join(c.__name__ for c in type(self).__mro__) + ')'


class Vehiculo(AsDictionaryMixin, DeQuienHeredoMixin, metaclass=abc.ABCMeta):

    def __init__(self, combustible='', **kwargs):
        print('\ninicializando un vehiculo')
        self.combustible = combustible
        # Imprimiendo los argumentos nombrados
        print(kwargs)

    def quien_soy(self):
        print("Soy un vehiculo")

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

    def __init__(self, owner, *args, **kwargs):
        # Haciendo mi inicialización
        print('\ninicializando un batimovil')
        # Imprimiendo los argumentos nombrados
        print(args)
        print(kwargs)
        # El dueño
        self.owner = owner
        # inicializando el modo por defecto
        self.modo = 'auto'
        self._clase = Automovil
        # self.clase = Automovil
        # Definiendo el modo actual
        # self.cambiar_a('auto')
        # Cargar el arma
        self.cargar_arma()

        super().__init__(*args, **kwargs)

    # Cambiar de un modo a otro
    def cambiar_a(self, modo):
        # el modo recibido es diferente al modo actual
        if modo != self.modo:
            # Paro el modo actual
            self.parar()
            # Cambio de modo
            match modo:
                case 'auto':
                    self._clase = Automovil
                    self.modo = modo
                case 'heli':
                    self._clase = Helicoptero
                    self.modo = modo
                case _:
                    raise Exception('Modo inexistente')
            # Arrancar
            self.arrancar()

    # La llamada al metodo parar de la clase de la que soy actualmente
    def arrancar(self):
        self._clase.arrancar(self)

    # La llamada al metodo parar de la clase de la que soy actualmente
    def parar(self):
        self._clase.parar(self)

    @property
    def clase(self):
        return self._clase.__name__


class ElPinguino(MixinArma):

    def __init__(self):
        print("Soy el pinguino")
        self.cargar_arma(25)


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 01 - Herencia ...")
    print()

    try:

        # Creando un auto
        print("*" * 80)
        print("Creando un automovil...")
        auto = Automovil()
        auto.quien_soy()
        print(auto.de_quien_heredo())
        print(auto.mi_mro())
        print(auto.to_dict())
        auto.arrancar()
        auto.correr()
        print()

        # Creando un helicoptero
        print("*" * 80)
        print("Creando un helicoptero...")
        heli = Helicoptero()
        heli.quien_soy()
        print(heli.de_quien_heredo())
        print(heli.mi_mro())
        print(heli.to_dict())
        heli.arrancar()
        heli.volar()
        print()

        # Ahora soy Batman
        print("*" * 80)
        print("Creando un Batimovil")
        bati = Batimovil(
            owner='Batman',
            combustible='diesel',
            hibrido=True,
            combustible_heli='gasolina avión'
        )
        bati.quien_soy()
        print(bati.de_quien_heredo())
        print(bati.mi_mro())
        print(bati.to_dict())

        print("Mostrando las propiedades")
        print("Combustible principal = ", bati.combustible)
        print("Combustible del helicoptero = ", bati.combustible_heli)
        print("Soy hibrido = ", bati.hibrido)
        print("Actualmente soy un", bati.clase)
        print()

        print("Arrancando el batimovil")
        bati.arrancar()
        print()

        # Disparando
        bati.disparar()
        print()

        print("Cambiando a helicoptero")
        bati.cambiar_a('heli')
        print("Actualmente soy un", bati.clase)
        print()

        # Disparando
        bati.disparar()
        print()

        pinguino = ElPinguino()
        while pinguino.disparos:
            pinguino.disparar()


    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

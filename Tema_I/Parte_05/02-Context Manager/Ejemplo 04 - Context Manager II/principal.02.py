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

# Una clase con el protocolo de manejador de contexto implementado

class HolaContextManager:

    def __init__(self, nombre = None):
        self.nombre = nombre

    def __enter__(self):
        print(f"Entrando en el contexto de ejecución {self.nombre}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Saliendo del contexto de ejecución {self.nombre}")
        print(self, exc_type, exc_val, exc_tb)

    def saluda(self):
        if self.nombre:
            return f"Hola {self.nombre}"
        else:
            return "Hola extraño"


# Programa principal
if __name__ == '__main__':

    print("Ejemplo 04.02 - Un manejador de contexto que saluda personalizadamente...\n")

    with HolaContextManager('Yoel') as hola1, HolaContextManager() as hola2:
        print(hola1.saluda())
        print(hola2.saluda())


# El fin...

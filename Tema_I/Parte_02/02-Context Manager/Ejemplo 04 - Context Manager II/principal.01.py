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
        print("Entrando en el contexto de ejecución")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Saliendo del contexto de ejecución")
        print(self, exc_type, exc_val, exc_tb)

    def saluda(self):
        if self.nombre:
            return f"Hola {self.nombre}"
        else:
            return "Hola extraño"


# Programa principal
if __name__ == '__main__':

    print("Ejemplo 04.01 - Un manejador de contexto que saluda personalizadamente...\n")

    # Se crea el objeto
    #    se llama al mé_todo __enter__
    # Su referencia se asigna a la variable local "holamundo"
    with HolaContextManager('Yoel') as hola:
        # Se usa la variable
        print(hola.saluda())
        # Al salir de este bloque se llama al mét_odo __exit__


# El fin...

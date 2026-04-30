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

class HolaMundoContextManager:

    def __enter__(self):
        print("Entrando en el contexto de ejecución")
        return "¡Hola mundo!"

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Saliendo del contexto de ejecución")
        print(self, exc_type, exc_val, exc_tb)


# Programa principal
if __name__ == '__main__':

    print("Ejemplo 04.00 - Un manejador de contexto tonto...\n")

    # Se crea el objeto
    #    se llama al mét_odo __enter__
    # Su referencia se asigna a la variable local "holamundo"
    with HolaMundoContextManager() as holamundo:
        # Se usa la variable
        print(holamundo)
        # Al salir de este bloque se llama al mé_todo __exit__


# El fin...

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

class ManagedFile:
    def __init__(self, filename):
        print('Inicializando la clase para manejar un fichero', filename)
        self.filename = filename

    def __enter__(self):
        print('Entrando en el manejador de contexto')
        self.file = open(self.filename, 'w')
        return self.file

    def __exit__(self, exc_type, exc_value, exc_traceback):
        # Si el fichero se abrio, el fichero se cierra
        if self.file:
            self.file.close()
        # Manejar la excepcion que ocurre
        if exc_type is not None:
            # En un programa real se puede poner este valor en el
            # log o tomar otras desiciones... eso queda de su parte
            print("Se ha manejado, mas bien ignorado la excepción.")
            print(" "*4, 'exc:', exc_type, exc_value)
        print('Saliendo del manejador de contexto')
        # Esta es la linea que indica que se termino ok
        # con esta linea el programa ya no aborta
        # y libera los recursos, objetivo del context manager
        return True

# Programa principal
if __name__ == '__main__':

    print("Ejemplo 061 - Un manejador de contexto para gestionar ficheros...\n")

    # En está parte no van a ocurrir errores
    # Se debe crear un fichero y escribirse una linea en el mismo
    print('Comienzo del bloque 1...')
    with ManagedFile('notes.txt') as f:
        print('Estoy haciendo algo...')
        f.write('Esto debe escribirse en el fichero...')
    print('Fin del bloque 1')
    print()

    # En está parte va a ocurrir un error

    # Se debiera crear un fichero y llamar a un metodo del fichero
    # como el metodo no existe en el bloque ocurre un error
    print('Comienzo del bloque 2...')
    with ManagedFile('notes2.txt') as f:
        print('Estoy haciendo algo...')
        # esta es la linea que provoca el error
        f.do_something()
    print('Fin del bloque 2')

    print()


# El fin...

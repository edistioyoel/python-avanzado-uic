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

# Programa principal
if __name__ == '__main__':

    print("Ejemplo 03.01 - Manejador de contexto...\n")

    # Utilizar un bloque protegido para preservar los recursos...
    fichero = None
    try:

        # Usar el manejador de contexto para abrir el fichero
        # y para leer de el...
        with open('fichero_texto.txt', 'r') as fichero:

            # Imprimir que tipo de fichero es...
            print("Propiedades de los ficheros...")
            print("Tipo de fichero", type(fichero))
            print("Codificación:", fichero.encoding)
            print("Cerrado:", fichero.closed)
            print("Cursor en:", fichero.tell())
            print()

            # Leer todas las lineas del fichero, una a una
            for linea in fichero:
                # imprimir la linea en la consola...
                print(linea.replace("\n", ""))
            print()

            print("Al finalizar la impresión de las lineas...")
            print("Cursor en:", fichero.tell())
            print()

    except Exception as e:
        print('Error:', e)

# El fin...

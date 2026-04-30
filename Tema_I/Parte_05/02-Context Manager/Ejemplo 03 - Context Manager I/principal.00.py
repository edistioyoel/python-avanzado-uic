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

# Trabajo con un fichero texto...

# Programa principal
if __name__ == '__main__':

    print("Ejemplo 03.00 - Lectura de un fichero texto...\n")

    # Utilizar un bloque protegido para preservar los recursos...
    fichero = None
    try:
        # Abrir el fichero... para leer de el...
        fichero = open('fichero_texto.txt', 'r')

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
    finally:
        # Cerrar el fichero...
        fichero.close()
        print("Al finalizar el bloque protegido...")
        print("Cerrado:", fichero.closed)

# El fin...

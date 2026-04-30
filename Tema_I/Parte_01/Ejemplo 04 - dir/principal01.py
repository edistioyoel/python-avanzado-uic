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

n = 0

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion dir()...")
    print()

    # Valores para los que se quiere calcular el factorial con ambas funciones
    numeros = [1, 15, 5, 20, 0]

    try:
        print("Usando dir()")
        print()

        # print("Llamando a dir() siun aregumentos")
        #
        # # Llamando a la función dir() y haciendo una copia
        # # para ver que tiene en este momento
        #
        # # Como dir se llamo sin argumentos, devolvera el mismo resultado que
        # # la llamada a locals()
        # dir_ = dir()
        #
        # # No se puede iterar directamente sobre dir porque
        # # la instruccion for lo cambia, y se produce un error
        # # consecuencia de la modificacion del diccionario
        #
        # # Iterando
        # for v in dir_:
        #     # Mostrando lel valor
        #     print(f"{v}")
        #
        # print("Llamando a dir pasando como argumento un objeto.")
        # print()

        # Llamando a la función dir() y haciendo una copia
        # para ver que tiene en este momento

        # Como dir se llamo con un argumento, explora el objeto y devuelve
        # la lista de atributos del mismo
        # puede cambiar n por print, numeros u otro elemento
        # haga el cambio y observe los resultados

        dir_ = dir(n)

        print()


    except Exception as e:
        print('Error:', e)
    finally:
        pass

# El fin...

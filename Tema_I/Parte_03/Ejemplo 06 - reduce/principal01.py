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

import timeit
from functools import partial


from functools import reduce

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion partial...")
    print()

    lista = [1, 2, 3, 4]

    resultado = reduce(lambda x, y: x * y, lista)

    print(resultado)

# El fin...

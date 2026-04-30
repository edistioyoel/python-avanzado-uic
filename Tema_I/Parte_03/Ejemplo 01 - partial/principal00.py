# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 1 - Uso básico de partial para crear funciones especializadas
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

# Definiendo una función general para aplicar el operador de multiplicacion dos valores
def multiply(x, y):
    return x * y

# Creando una funcion para multiplicar siempre por 2
double = partial(multiply, y=2)

# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion partial...")
    print()

    print(f"{double(10)=}")

# El fin...

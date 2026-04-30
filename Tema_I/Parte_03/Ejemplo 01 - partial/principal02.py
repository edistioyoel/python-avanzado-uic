# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 3 - Partial en combinación con funciones de orden superior
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

from functools import partial


def apply_operation(func, numbers):
    return [func(x) for x in numbers]

def add_constant(x, constant):
    return x + constant

if __name__ == '__main__':
    print("\nEjemplo # 3 - Partial con listas y funciones...")
    print()
    add_10 = partial(add_constant, constant=10)
    numbers = [1, 2, 3, 4, 5]
    result = apply_operation(add_10, numbers)
    print(f"Original: {numbers}")
    print(f"Sumando 10 a cada elemento: {result}")

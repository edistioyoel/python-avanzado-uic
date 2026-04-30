# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 2 - Partial con múltiples argumentos preestablecidos
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

from functools import partial


def power(base, exponent, modulus=None):
    result = base ** exponent
    return result if modulus is None else result % modulus

# Creando funciones para calcular cuadrados y cubos
square = partial(power, exponent=2)
cube = partial(power, exponent=3)
modular_square = partial(power, exponent=2, modulus=5)

if __name__ == '__main__':
    print("\nEjemplo # 2 - Partial con múltiples argumentos...")
    print()
    print(f"{square(4)=}")
    print(f"{cube(3)=}")
    print(f"{modular_square(7)=}")
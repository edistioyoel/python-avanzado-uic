# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 5 - Partial con clases y métodos
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

from functools import partial


class Calculator:

    def __init__(self, base_value):
        self.base_value = base_value

    def calculate(self, operation, value):
        if operation == "add":
            return self.base_value + value
        elif operation == "multiply":
            return self.base_value * value
        return None


def create_calculator(base_val):
    calc = Calculator(base_val)
    # Crear métodos especializados usando partial
    add_method = partial(calc.calculate, operation="add")
    multiply_method = partial(calc.calculate, operation="multiply")
    return add_method, multiply_method


if __name__ == '__main__':
    print("\nEjemplo # 5 - Partial con clases...")
    print()
    add_five, multiply_three = create_calculator(10)
    print(f"Base value: 10")
    print(f"Sumando 5 a la base: {add_five(5)=}")
    print(f"Multiplicando por 3: {multiply_three(3)=}")

# El fin...

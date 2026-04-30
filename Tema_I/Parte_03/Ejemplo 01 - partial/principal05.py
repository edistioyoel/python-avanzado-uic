# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 6 - Gestión de nómina (vida real)
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

from functools import partial


def calculate_salary(gross_amount, deductions, bonuses=0):
    """Calcula el salario neto con deducciones y bonificaciones"""
    total_gross = gross_amount + bonuses
    net_salary = total_gross - deductions
    return max(0, net_salary)


# Crear funciones para diferentes tipos de empleados
manager_salary = partial(calculate_salary, deductions=1500, bonuses=2000)
developer_salary = partial(calculate_salary, deductions=800, bonuses=1000)
intern_salary = partial(calculate_salary, deductions=200)

if __name__ == '__main__':
    print("\nEjemplo # 6 - Gestión de nómina (vida real)...")
    print()
    print(f"Manager con salario base $5000: ${manager_salary(5000):.2f}")
    print(f"Developer con salario base $4000: ${developer_salary(4000):.2f}")
    print(f"Intern con salario base $2000: ${intern_salary(2000):.2f}")



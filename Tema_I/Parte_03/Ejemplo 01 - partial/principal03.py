# =====================================================================================================================
# Ejemplos Curso Programacion en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Ejemplo # 4 - Sistema de cálculo de impuestos (vida real)
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Títular
# ---------------------------------------------------------------------------------------------------------------------
# Última revision: 24/04/2026
# =====================================================================================================================

from functools import partial

def calculate_tax(amount, tax_rate, deduction=0):
    """Calcula el impuesto sobre una cantidad con tarifa y deducción"""
    tax = amount * tax_rate
    return max(0, tax - deduction)

# Crear funciones especializadas para diferentes tipos de impuestos
vat_13 = partial(calculate_tax, tax_rate=0.13)

income_tax_15 = partial(calculate_tax, tax_rate=0.15)

sales_tax_8 = partial(calculate_tax, tax_rate=0.08)

if __name__ == '__main__':
    print("\nEjemplo # 4 - Sistema de impuestos (vida real)...")
    print()
    print(f"Venta de $1000 con IVA 13%: ${vat_13(1000):.2f}")
    print(f"Ingreso de $50,000 con impuesto 15%: ${income_tax_15(50000):.2f}")
    print(f"Compra de $200 con impuesto de venta 8%: ${sales_tax_8(200):.2f}")

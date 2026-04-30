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

from functools import reduce

# Función definida por el usuario para acumular productos
def multiply_and_accumulate(acc, item):
    return acc + (item[1] * item[2])  # Suma de precios * cantidades

# Otra forma más clara:
def calcular_total(ventas):
    return reduce(lambda acc, item: acc + item[1] * item[2], ventas, 0)


# Programa principal

if __name__ == '__main__':

    print("Ejemplo # 1 - Uso de la funcion partial...")
    print()

    ventas = [('manzanas', 5, 2.0), ('naranjas', 3, 1.5)]

    total_costo = reduce(multiply_and_accumulate, ventas, 0)

    print(total_costo)  # Resultado: 14.5 (5*2 + 3*1.5)

    print(calcular_total)

# El fin...

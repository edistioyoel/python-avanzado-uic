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

def calcular(a, b):
    c = a + b
    d = c * 2
    print("Variables locales:", locals())

# Programa principal
if __name__ == '__main__':

    print("Ejemplo # 2.1 - Uso de la funcion locals()...")
    print()

    calcular(1,2)

# El fin...

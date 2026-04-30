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

def log_locals(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"Variables locales después de {func.__name__}: {locals()}")
        return result
    return wrapper

@log_locals
def test():
    a = 10
    b = 20
    return a + b


# Programa principal
if __name__ == '__main__':

    print("Ejemplo # 2.1 - Uso de la funcion locals()...")
    print()

    test()

# El fin...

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

# Invertir un slice de una cadena de caracteres
def reverse_slice(text: str, start: int, end: int) -> str:
    return text[start:end][::-1]


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 01 - Anotaciones ...")
    print()

    try:
        cadena = 'abcdefghijklmnñopqrstuvwxyz'

        print(f"{cadena = }")
        print()

        # Esto esta ok..
        print(f"{reverse_slice(cadena, 10, 15) = }")
        print()

        # Esto no...
        # print(reverse_slice(cadena,10.1,15))

        # Esto tampoco...
        # print(reverse_slice(cadena,10,15) + 3)

        # Imprimiendo las anotaciones
        for k, v in reverse_slice.__annotations__.items():
            print(f'{k} {v}')

    except Exception as e:
        print("Excepción: ", e)

# El fin...

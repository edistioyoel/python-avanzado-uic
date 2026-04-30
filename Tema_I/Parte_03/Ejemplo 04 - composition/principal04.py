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

def compose(*funcs):
    """
    Crea una función que aplica varias funciones en orden inverso.
    Ejemplo: compose(f, g)(x) aplicará primero f(x) y luego g(f(x)).
    """

    def result_func(x):
        # Se usa reversed() porque si queremos aplicar [f, g] secuencialmente como g(f(x)),
        # necesitamos iterar en orden inverso: primero g sobre el resultado de f?
        # ¡No! En realidad, con esta implementación se ejecutan las funciones PASADAS
        # DE ACUERDO AL ORDEN REVERSO.

        # Si queremos aplicar: primer F luego G, debemos pasar [G, F].
        # Esto es un estándar común en matemáticas, pero confuso para humanos.
        # Aquí aplicaremos las funciones EN EL ORDEN QUE LLEGAN (sin reverse),
        # para que la intuición del usuario sea correcta: compose(f, g) = f(g(x)).

        for f in funcs:  # Eliminamos reversed() para cumplir con la lógica intuitiva de la llamada
            x = f(x)
        return x

    return result_func


# Ejemplo 1: Lógica de Tipos Compatibles (Numeros -> String)
def saludar(nombre):
    return f"Hola, {nombre}"


def agregar_amigo(amigos):
    estado = "¡Excelente!" if amigos >= 2 else "Poca gente"
    return f"{amigos}: {estado}"

processar = compose(agregar_amigo, saludar)

print(f"Saludo: {saludar('Ana')}")
print(f"Info amigos: {agregar_amigo(3)}")

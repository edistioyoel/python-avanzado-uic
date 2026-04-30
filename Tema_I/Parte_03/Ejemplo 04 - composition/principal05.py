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

def mayusculas(text):
    return text.upper()

def agregar_exclamacion(text):
    return text + "!"

def agregar_prefijo(text):
    return "MSG: " + text

# Con pipe (izquierda → derecha)
procesar = pipe(
    mayusculas,
    agregar_exclamacion,
    agregar_prefijo
)

resultado = procesar("hola")
# "hola" → "HOLA" → "HOLA!" → "MSG: HOLA!"
print(resultado)  # MSG: HOLA!
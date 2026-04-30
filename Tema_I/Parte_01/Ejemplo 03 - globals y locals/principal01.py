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
# Variables globales
usuario_actual = "admin"
version_sistema = "1.0.0"
base_datos_conectada = True


def registrar_actividad(funcion_nombre, **kwargs):
    """Función que registra información sobre una función"""
    print(f"=== REGISTRO DE ACTIVIDAD ===")
    print(f"Función: {funcion_nombre}")
    print(f"Variables globales usadas: {list(globals().keys())}")

    # Mostrar variables locales
    if kwargs:
        print("Parámetros recibidos:", kwargs)

    return True


def procesar_usuario(nombre, edad, correo):
    """Función que procesa datos de usuario"""

    # Registramos el inicio con locals()
    registrar_actividad("procesar_usuario", **locals())

    # Variables locales
    activo = True
    nivel_acceso = "premium"

    # Simulamos un proceso
    resultado = f"Usuario {nombre} procesado"

    # Mostramos información de lo que sucedió en este scope
    print("Variables locales después del proceso:")
    for key, value in locals().items():
        if not key.startswith('_'):  # Evitamos variables internas
            print(f"  {key}: {value}")

    return resultado


def gestionar_sistema(acciones):
    """Función que gestiona múltiples acciones"""

    # Acceder a variables globales
    print("=== ACCESO A VARIABLES GLOBALES ===")
    print(f"Usuario actual: {globals()['usuario_actual']}")
    print(f"Versión del sistema: {globals()['version_sistema']}")
    print(f"Conexión BD: {globals()['base_datos_conectada']}")

    # Variables locales
    estado = "ejecutando"
    procesos_completados = 0

    print("\n=== VARIABLES LOCALES ===")
    for key, value in locals().items():
        if not key.startswith('_'):
            print(f"  {key}: {value}")

    return f"Acciones completadas: {len(acciones)}"


# Ejecutamos los ejemplos
print("1. Procesando usuario:")
resultado = procesar_usuario("Carlos", 25, "carlos@email.com")
print(f"Resultado: {resultado}\n")

print("\n2. Gestionando sistema:")
acciones = ["login", "consulta", "actualizacion"]
gestionar_sistema(acciones)

# El fin...

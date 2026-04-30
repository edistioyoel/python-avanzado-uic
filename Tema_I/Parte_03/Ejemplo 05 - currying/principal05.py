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
import inspect
from functools import wraps


def curry(func):
    sig = inspect.signature(func)
    total_params = len(sig.parameters)  # ← Cuenta TODOS los parámetros (obligatorios + opcionales)

    @wraps(func)
    def wrapper(*args, **kwargs):
        # Solo ejecuta cuando se han acumulado suficientes argumentos
        if len(args) + len(kwargs) >= total_params:
            return func(*args, **kwargs)
        # Si no, devuelve una función que une los argumentos recibidos con los nuevos
        return lambda *new_args, **new_kwargs: wrapper(*args, *new_args, **{**kwargs, **new_kwargs})

    return wrapper


@curry
def construir_query(tabla, columnas=None, condicion="", limite=10):
    cols = ", ".join(columnas) if columnas else "*"
    cond = f" WHERE {condicion}" if condicion else ""
    return f"SELECT {cols} FROM {tabla}{cond} LIMIT {limite}"


# Flujo curried correcto
query_base = construir_query("usuarios")  # 1/4 args → devuelve función
query_admin = query_base(["id", "nombre", "rol"])  # 2/4 args → devuelve función
query_activos = query_admin("estado = 'activo'")  # 3/4 args → devuelve función
query_final = query_activos(limite=5)  # 4/4 args → ¡EJECUTA!

print(query_final)
# Salida: SELECT id, nombre, rol FROM usuarios WHERE estado = 'activo' LIMIT 5
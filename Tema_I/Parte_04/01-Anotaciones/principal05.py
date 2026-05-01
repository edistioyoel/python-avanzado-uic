# =====================================================================================================================
# Ejemplos Curso Programación en Python (Avanzado)
# ---------------------------------------------------------------------------------------------------------------------
# Elaborado por:
#   Dr.C. Edistio Yoel Verdecia Martinez
#   edistioyoel@gmail.com
#   Profesor Titular
# ---------------------------------------------------------------------------------------------------------------------
# Última revisión: 24/04/2026
# Módulo: Anotaciones de Tipo en Python
# Ejemplo #05: ParamSpec — Decoradores que preservan firmas y tipos estáticos
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# Tipar decoradores es un desafío clásico: la función envoltoria (wrapper) suele perder la firma original.
# → Sin ParamSpec: se usa Callable[..., Any], lo que desactiva la verificación de argumentos.
# → Con ParamSpec (Python 3.10+): capturamos los tipos de *args y **kwargs para preservar el contrato.
# → TypeVar se usa para el tipo de retorno.
# → functools.wraps() preserva metadatos en runtime (__name__, __doc__), pero NO tipos estáticos.
# → ParamSpec + TypeVar + wraps = Decorador tipado completo y profesional.

from typing import Callable, ParamSpec, TypeVar
from functools import wraps
import time

# =====================================================================================================================
# DEFINICIÓN DE VARIABLES DE TIPO PARA DECORADORES
# =====================================================================================================================

# P captura la firma de parámetros (tipos y nombres) de la función decorada
P = ParamSpec("P")
# R captura el tipo de retorno
R = TypeVar("R")

# =====================================================================================================================
# DECORADOR TIPADO CON PARAMSPEC
# =====================================================================================================================

def cronometrar(func: Callable[P, R]) -> Callable[P, R]:
    """
    Decorador que mide el tiempo de ejecución preservando la firma estática.
    Gracias a ParamSpec, mypy/IDEs siguen conociendo los tipos de entrada y salida.
    """
    @wraps(func)  # ← Preserva __name__, __doc__, etc. en runtime
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        duracion = time.perf_counter() - inicio
        print(f"  ⏱️  {func.__name__}() ejecutado en {duracion:.4f}s")
        return resultado
    return wrapper

# =====================================================================================================================
# FUNCIONES PARA DEMOSTRACIÓN
# =====================================================================================================================

@cronometrar
def calcular_factorial(n: int) -> int:
    """Calcula el factorial de un número entero no negativo."""
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

@cronometrar
def buscar_usuario(db: dict[str, str], usuario_id: str) -> str | None:
    """Busca un usuario en un diccionario simulado de base de datos."""
    time.sleep(0.01)  # Simula latencia
    return db.get(usuario_id)

# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    print("📘 Ejemplo #05 — ParamSpec: Decoradores que preservan firmas estáticas")
    print("─" * 70)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 1: Preservación de tipos en runtime y estática
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Uso del decorador con inferencia correcta")
    print()

    # ✅ mypy/IDEs saben que calcular_factorial espera (int) y retorna int
    factorial_10 = calcular_factorial(10)
    print(f"   10! = {factorial_10} (tipo inferido: int)")
    print()

    # ✅ mypy/IDEs saben que buscar_usuario espera (dict[str, str], str) y retorna str | None
    bd_simulada = {"u001": "Ana", "u002": "Luis", "u003": "María"}
    usuario = buscar_usuario(bd_simulada, "u002")
    print(f"   Usuario encontrado: {usuario!r} (tipo inferido: str | None)")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 2: Error estático detectado por mypy
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 2: mypy rechaza argumentos incorrectos a pesar del decorador")
    print("   💡 Sin ParamSpec, este error pasaría desapercibido (Any lo oculta).")
    print("   🔍 mypy reportaría:")
    print("      error: Argument 1 to \"calcular_factorial\" has incompatible type \"str\"; expected \"int\"  [arg-type]")
    print()

    try:
        # Forzamos error para demo. En producción real, NO use type: ignore
        resultado_erroneo = calcular_factorial("10")  # type: ignore[arg-type]
        print(f"   → Python ejecutó (fallará internamente): {resultado_erroneo}")
    except (TypeError, ValueError) as e:
        print(f"   → Error en runtime: {type(e).__name__}: {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 3: Diferencia entre functools.wraps y ParamSpec
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 3: wraps vs ParamSpec — ¿Qué preserva cada uno?")
    print(f"   Nombre en runtime (gracias a @wraps): {calcular_factorial.__name__}")
    print(f"   Docstring en runtime (gracias a @wraps): {calcular_factorial.__doc__.split(chr(10))[0]}")
    print()
    print("   💡 @wraps → Preserva metadatos para herramientas en runtime (help(), sphinx, logging)")
    print("   💡 ParamSpec → Preserva contratos de tipos para chequeo estático (mypy, pyright, IDEs)")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🚀 BONUS: Compatibilidad con Python < 3.10
    # ─────────────────────────────────────────────────────────────────────────
    print("🚀 Bonus: Compatibilidad con Python < 3.10")
    print("   💡 Si usa Python 3.9 o inferior, instale: pip install typing_extensions")
    print("   📝 Reemplace: from typing import ParamSpec → from typing_extensions import ParamSpec")
    print("   ✅ El resto de la sintaxis permanece idéntica.")
    print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ ParamSpec captura *args y **kwargs tipados de la función original.")
    print("   2️⃣ Combine P.args/P.kwargs en el wrapper para mantener la firma.")
    print("   3️⃣ Use TypeVar para el tipo de retorno (R).")
    print("   4️⃣ @wraps y ParamSpec son complementarios: runtime + estático.")
    print("   5️⃣ Evite Callable[..., Any] en decoradores; destruye la seguridad de tipos.")
    print()
    print("🔗 Recursos:")
    print("   • typing.ParamSpec: https://docs.python.org/3/library/typing.html#typing.ParamSpec")
    print("   • PEP 612 – ParamSpec: https://peps.python.org/pep-0612/")
    print("   • functools.wraps: https://docs.python.org/3/library/functools.html#functools.wraps")
    print("─" * 70)
    print("✅ Fin del Ejemplo #05")
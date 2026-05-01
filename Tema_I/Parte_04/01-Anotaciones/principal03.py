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
# Ejemplo #03: Genéricos con TypeVar — Preservación de información de tipos en funciones polimórficas
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# Los genéricos permiten escribir funciones o clases que operan sobre múltiples tipos
# sin perder la información de tipo específica. En lugar de usar `Any` (que desactiva el chequeo),
# `TypeVar` crea una "variable de tipo" que el type-checker rastrea a lo largo de la ejecución.
# → En runtime, Python NO valida ni restringe estos tipos (type erasure).
# → Su valor exclusivo es estático: IDEs, refactorización segura y mypy/pyright.

from typing import TypeVar, Sequence, Iterable, reveal_type

# =====================================================================================================================
# DEFINICIÓN DE VARIABLES DE TIPO
# =====================================================================================================================

# ✅ TypeVar sin restricciones: puede ser CUALQUIER tipo
T = TypeVar('T')

# ✅ TypeVar restringido (opcional): solo acepta los tipos explícitos
# Útil cuando la lógica interna depende de operadores específicos (ej: +, *, math)
N = TypeVar('N', int, float)


# =====================================================================================================================
# FUNCIONES GENÉRICAS
# =====================================================================================================================

def primer_elemento(seq: Sequence[T]) -> T | None:
    """
    Retorna el primer elemento de una secuencia manteniendo su tipo original.

    Si seq es list[int], mypy infiere que retorna int | None.
    Si seq es list[str], mypy infiere que retorna str | None.
    """
    return seq[0] if seq else None


def filtrar_por_tipo(items: Iterable[T], tipo: type[T]) -> list[T]:
    """
    Filtra elementos de un iterable que coincidan con el tipo especificado.
    Mantiene la coherencia de tipos en la lista de salida.
    """
    return [item for item in items if isinstance(item, tipo)]


def combinar_diccionarios(d1: dict[str, T], d2: dict[str, T]) -> dict[str, T]:
    """
    Combina dos diccionarios con la misma estructura de valores.
    Evita mezclar valores de tipos incompatibles.
    """
    resultado = d1.copy()
    resultado.update(d2)
    return resultado


# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    print("📘 Ejemplo #03 — Genéricos con TypeVar: Polimorfismo con seguridad estática")
    print("─" * 70)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 1: Inferencia de tipos en funciones genéricas
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Mypy infiere tipos distintos según el argumento")
    print()

    nums = [10, 20, 30, 40]
    palabras = ["alpha", "beta", "gamma"]

    p1 = primer_elemento(nums)  # mypy: int | None
    p2 = primer_elemento(palabras)  # mypy: str | None

    print(f"   primer_elemento([10,20,30]) → {p1!r} (tipo inferido: int)")
    print(f"   primer_elemento(['a','b','c']) → {p2!r} (tipo inferido: str)")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 2: Filtrado seguro con preservación de tipo
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 2: filtrar_por_tipo mantiene coherencia en la salida")
    print()

    mezcla: list[int | str | float] = [1, "dos", 3.0, "cuatro", 5]
    solo_ints = filtrar_por_tipo(mezcla, int)
    solo_strs = filtrar_por_tipo(mezcla, str)

    print(f"   Mezcla original: {mezcla}")
    print(f"   Solo ints      : {solo_ints}  (mypy: list[int])")
    print(f"   Solo strs      : {solo_strs}  (mypy: list[str])")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 3: Error estático — Mezclar tipos incompatibles en genéricos
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 3: mypy rechaza combinar diccionarios con valores distintos")
    print("   💡 En runtime Python lo permite, pero mypy detecta la incoherencia:")
    print()
    print("   d_ints: dict[str, int]   = {'a': 1, 'b': 2}")
    print("   d_strs: dict[str, str]   = {'c': 'x', 'd': 'y'}")
    print("   combinar_diccionarios(d_ints, d_strs)  # ❌ mypy: Incompatible type")
    print()

    d_ints = {'a': 1, 'b': 2}
    d_strs = {'c': 'x', 'd': 'y'}

    try:
        combinado = combinar_diccionarios(d_ints, d_strs)  # type: ignore[arg-type]
        print(f"   → Python ejecutó: {combinado}")
        print("   ⚠️ Runtime OK, pero estáticamente incorrecto. Evite en producción.")
    except Exception as e:
        print(f"   → Error inesperado: {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 4: reveal_type() — Herramienta exclusiva de mypy
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 4: reveal_type() (SOLO para depuración estática con mypy)")
    print("   💡 Esta función NO existe en runtime. Lanzará NameError si se ejecuta.")
    print("   📋 Úsela en código fuente y ejecútela con: mypy ejemplo03.py")
    print()
    print("   # Ejemplo de uso en código:")
    print("   # reveal_type(p1)  # mypy: Revealed type is 'builtins.int | None'")
    print("   # reveal_type(solo_ints)  # mypy: Revealed type is 'builtins.list[builtins.int]'")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🚀 BONUS: Sintaxis moderna PEP 695 (Python 3.12+)
    # ─────────────────────────────────────────────────────────────────────────
    print("🚀 Bonus: Sintaxis PEP 695 (Python 3.12+) — Sin TypeVar explícito")
    print("   💡 En 3.12+ puede escribir: def primer[T](seq: Sequence[T]) -> T | None:")
    print("   ✅ Elimina la declaración T = TypeVar('T'). Más limpio y estándar.")
    print("   🔗 PEP 695: https://peps.python.org/pep-0695/")
    print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ TypeVar preserva información de tipos en funciones polimórficas.")
    print("   2️⃣ Evite Any; prefiera T para mantener seguridad estática.")
    print("   3️⃣ Use Sequence/Iterable en lugar de list para mayor flexibilidad.")
    print("   4️⃣ reveal_type() es solo para mypy, NO es válido en runtime.")
    print("   5️⃣ En Python 3.12+, use sintaxis def func[T](...) → T para mayor claridad.")
    print()
    print("🔗 Recursos:")
    print("   • typing.TypeVar: https://docs.python.org/3/library/typing.html#typing.TypeVar")
    print("   • PEP 484 – Generics: https://peps.python.org/pep-0484/#generics")
    print("   • PEP 695 – Type Parameter Syntax: https://peps.python.org/pep-0695/")
    print("─" * 70)
    print("✅ Fin del Ejemplo #03")
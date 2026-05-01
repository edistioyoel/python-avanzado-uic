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
# Ejemplo #01: Función básica con type hints — Demostración de comportamiento runtime vs. chequeo estático
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# Las anotaciones de tipo (type hints) en Python son METADATOS.
# → El intérprete de Python NO las valida en tiempo de ejecución por defecto.
# → Su propósito principal es: documentación, autocompletado en IDEs, y chequeo estático con herramientas como mypy/pyright.
# → Para validación en runtime, se requieren librerías adicionales (pydantic, beartype, typeguard).


def reverse_slice(
    text: str,
    start: int,
    end: int
) -> str:
    """
    Invierte un slice de una cadena de caracteres.

    Args:
        text (str): Cadena de entrada.
        start (int): Índice inicial del slice (inclusivo).
        end (int): Índice final del slice (exclusivo).

    Returns:
        str: Subcadena invertida.

    Example:
        >>> reverse_slice("abcdef", 1, 4)
        'dcb'
    """
    return text[start:end][::-1]


# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    # 🎯 Objetivo: Mostrar que Python permite ejecutar código con tipos incorrectos,
    #             pero las herramientas estáticas (mypy) detectan errores ANTES de ejecutar.

    print("📘 Ejemplo #01 — Anotaciones de Tipo: Comportamiento Runtime vs. Estático")
    print("─" * 70)
    print()

    # 🔹 Datos de prueba
    cadena: str = 'abcdefghijklmnñopqrstuvwxyz'
    print(f"{'Cadena original':20s} = {cadena!r}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ CASO 1: Llamada correcta — tipos coinciden con las anotaciones
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Argumentos válidos (int, int) → Resultado esperado")
    resultado_ok = reverse_slice(cadena, 10, 15)
    print(f"   reverse_slice(cadena, 10, 15) = {resultado_ok!r}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # ⚠️ CASO 2: Error de tipo en argumento — Python lo permite, mypy lo rechaza
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 2: Argumento inválido (float en lugar de int)")
    print("   💡 Python NO lanza error en runtime (las anotaciones no se ejecutan)")
    print("   🔍 Pero mypy SÍ reportaría:")
    print("      error: Argument 2 to \"reverse_slice\" has incompatible type \"float\"; expected \"int\"  [arg-type]")
    print()

    try:
        # Forzamos el error de tipo para mostrar el comportamiento real de Python
        # Usamos type: ignore para silenciar advertencias del linter en este ejemplo didáctico
        resultado_error_tipo = reverse_slice(cadena, 10.1, 15)  # type: ignore[arg-type]
        print(f"   → Python ejecutó: reverse_slice(cadena, 10.1, 15) = {resultado_error_tipo!r}")
        print("   ⚠️ ¡Cuidado! El código se ejecutó, pero el resultado puede ser inesperado.")
    except TypeError as e:  # ✅ Capturamos el error específico, no Exception genérico
        print(f"   → TypeError capturado: {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # ⚠️ CASO 3: Error en operación de retorno — mypy detecta incompatibilidad
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 3: Operación inválida con el valor de retorno")
    print("   💡 reverse_slice retorna str, pero intentamos sumar un int")
    print("   🔍 mypy reportaría:")
    print("      error: Unsupported operand types for + (\"str\" and \"int\")  [operator]")
    print()

    try:
        # Nuevamente, type: ignore para fines demostrativos
        resultado_error_op = reverse_slice(cadena, 10, 15) + 3  # type: ignore[operator]
        print(f"   → Resultado inesperado: {resultado_error_op!r}")
    except TypeError as e:
        print(f"   → TypeError en runtime (operación str + int): {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔍 INTROSPECCIÓN: Acceso a __annotations__ en tiempo de ejecución
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Introspección: Contenido de __annotations__")
    print("   💡 Las anotaciones se almacenan como un diccionario en la función")
    print()
    for nombre_param, tipo_annot in reverse_slice.__annotations__.items():
        if nombre_param == 'return':
            print(f"   → Retorna : {tipo_annot}")
        else:
            print(f"   → {nombre_param:8s} : {tipo_annot}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🧪 BONUS OPCIONAL: Validación en runtime con beartype (si está instalada)
    # ─────────────────────────────────────────────────────────────────────────
    # Descomentar las siguientes líneas si desea mostrar validación estricta:
    #
    # from beartype import beartype
    # reverse_slice_validado = beartype(reverse_slice)
    #
    # print("🧪 Bonus: Validación runtime con @beartype")
    # try:
    #     reverse_slice_validado(cadena, 10.1, 15)  # ← Ahora SÍ lanza error
    # except Exception as e:
    #     print(f"   → Error detectado en runtime: {type(e).__name__}: {e}")
    # print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ Las anotaciones de tipo NO se ejecutan por defecto en Python.")
    print("   2️⃣ Su valor principal es el chequeo estático (mypy, pyright, ruff).")
    print("   3️⃣ Mejoran la documentación, autocompletado y mantenibilidad del código.")
    print("   4️⃣ Para validación en runtime, use librerías como beartype o pydantic.")
    print("   5️⃣ Siempre prefiera capturar excepciones específicas (TypeError) en lugar de Exception genérico.")
    print()
    print("🔗 Recursos:")
    print("   • Documentación oficial: https://docs.python.org/3/library/typing.html")
    print("   • mypy cheatsheet: https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html")
    print("   • PEP 484 – Type Hints: https://peps.python.org/pep-0484/")
    print("─" * 70)
    print("✅ Fin del Ejemplo #01")
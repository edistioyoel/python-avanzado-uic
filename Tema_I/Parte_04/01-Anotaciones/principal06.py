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
# Ejemplo #06: Literal + TypedDict — Esquemas ligeros y validación estática de diccionarios
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# Los diccionarios `dict[str, Any]` son peligrosos en proyectos grandes: ocultan la estructura esperada.
# → `TypedDict` permite definir diccionarios con claves y tipos fijos, mejorando autocompletado y detección de errores.
# → `Literal` restringe valores a un conjunto discreto (ej: estados, categorías, códigos HTTP).
# → `Required` / `NotRequired` (PEP 655, Python 3.11+) controlan opcionalidad sin usar `total=False/True` global.
# → ⚠️ TypedDict SOLO valida estáticamente. En runtime, Python no rechaza claves extra ni verifica tipos.
# → Para validación en ejecución, use `pydantic`, `dataclasses` o `attrs`.

from typing import Literal, TypedDict, NotRequired, Annotated
import json

# =====================================================================================================================
# DEFINICIÓN DE TIPOS LITERALES Y ESQUEMAS
# =====================================================================================================================

# ✅ Valores discretos con autocompletado y chequeo estricto
EstadoEnvio = Literal["pendiente", "en_transito", "entregado", "devuelto", "cancelado"]
Prioridad = Literal[1, 2, 3, 4, 5]


# ✅ TypedDict moderno con PEP 655 (Python 3.11+)
# Por defecto, total=True → todas las claves son requeridas.
# NotRequired marca explícitamente las opcionales.
class Pedido(TypedDict):
    id: int
    cliente: str
    estado: EstadoEnvio
    prioridad: Prioridad
    direccion_envio: NotRequired[str]
    notas: NotRequired[str]


# ✅ TypeAlias para firmas complejas (PEP 613 / 3.10+)
PedidoProcesado = dict[str, object]  # Simulación de salida transformada


# =====================================================================================================================
# FUNCIONES QUE USAN LOS ESQUEMAS
# =====================================================================================================================

def validar_pedido(pedido: Pedido) -> bool:
    """Verifica lógica de negocio usando tipos estáticos como documentación viva."""
    if pedido["prioridad"] in (4, 5) and pedido["estado"] != "pendiente":
        return False  # Prioridad alta solo al iniciar
    return True


def actualizar_estado(pedido: Pedido, nuevo_estado: EstadoEnvio) -> Pedido:
    """Actualiza el estado manteniendo el contrato del esquema."""
    pedido["estado"] = nuevo_estado
    return pedido


# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    print("📘 Ejemplo #06 — Literal + TypedDict: Esquemas estáticos sin boilerplate")
    print("─" * 70)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 1: Creación y uso correcto del esquema
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Diccionario conforma al TypedDict")
    print()

    nuevo_pedido: Pedido = {
        "id": 1024,
        "cliente": "Dra. Martínez",
        "estado": "pendiente",
        "prioridad": 3
        # "direccion_envio" y "notas" son opcionales ✅
    }

    print(f"   Pedido válido: {json.dumps(nuevo_pedido, indent=2, ensure_ascii=False)}")
    print(f"   ¿Lógica correcta? {validar_pedido(nuevo_pedido)}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 2: Error estático — Literal inválido
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 2: mypy rechaza valores fuera del Literal definido")
    print("   💡 Python permite cualquier string en runtime, pero mypy lo detecta:")
    print("      error: Incompatible types (Literal['archivado'] not in EstadoEnvio)")
    print()

    try:
        # type: ignore para fines demostrativos
        pedido_erroneo: Pedido = {  # type: ignore[typeddict-item]
            "id": 1025,
            "cliente": "Ing. López",
            "estado": "archivado",  # ❌ No está en Literal
            "prioridad": 2
        }
        print("   → Python lo aceptó, pero rompe el contrato de tipos.")
    except Exception as e:
        print(f"   → Error inesperado: {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 3: Error estático — Tipo incorrecto en valor numérico
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 3: mypy detecta prioridad fuera de rango o tipo erróneo")
    print("   💡 Prioridad es Literal[1,2,3,4,5]. Asignar 0 o 'alta' es inválido.")
    print()

    try:
        pedido_tipo_erroneo: Pedido = {  # type: ignore[typeddict-item]
            "id": 1026,
            "cliente": "Sr. Ruiz",
            "estado": "pendiente",
            "prioridad": "alta"  # ❌ str != Literal[int]
        }
        print("   → Python ejecutó, pero mypy marca incompatibilidad de tipos.")
    except Exception as e:
        print(f"   → Error en runtime: {e}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 4: Annotated + metadatos para validación futura
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 4: Uso de Annotated para metadatos (compatibilidad con Pydantic/Beartype)")
    print("   💡 Las anotaciones pueden llevar metadata sin afectar el chequeo estático")
    print()

    IdPedido = Annotated[int, {"min": 1, "max": 99999}]

    # Esto NO valida en runtime por sí solo, pero habilita herramientas externas:
    # from pydantic import TypeAdapter
    # validador = TypeAdapter(IdPedido)
    # validador.validate_python(0)  # ← Lanzaría ValidationError

    print("   ✅ Annotated permite acoplar esquemas estáticos con validadores runtime.")
    print("   🔗 Úselo en APIs FastAPI, CLIs o pipelines de datos.")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🚀 BONUS: TypedDict vs dataclass vs Pydantic
    # ─────────────────────────────────────────────────────────────────────────
    print("🚀 Bonus: ¿Cuándo usar cada estructura de datos?")
    print("   • TypedDict     → APIs ligeras, configuración, DTOs, mypy/pylance friendly")
    print("   • @dataclass    → Modelos con métodos, inmutabilidad opcional, sin validación runtime")
    print("   • Pydantic      → Validación estricta en runtime, serialización, APIs web")
    print("   • Annotated     → Puente entre estático y runtime (FastAPI, CLI, validadores)")
    print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ TypedDict reemplaza dict[str, Any] con estructura auto-documentada.")
    print("   2️⃣ Literal restringe valores a un conjunto explícito y seguro.")
    print("   3️⃣ NotRequired/Required (3.11+) dan control granular de opcionalidad.")
    print("   4️⃣ TypedDict NO valida en runtime; use pydantic/dataclass si lo necesita.")
    print("   5️⃣ Annotated es el estándar moderno para metadatos y validación híbrida.")
    print()
    print("🔗 Recursos:")
    print("   • PEP 589 – TypedDict: https://peps.python.org/pep-0589/")
    print("   • PEP 586 – Literal: https://peps.python.org/pep-0586/")
    print("   • PEP 655 – Required/NotRequired: https://peps.python.org/pep-0655/")
    print("   • PEP 593 – Annotated: https://peps.python.org/pep-0593/")
    print("─" * 70)
    print("✅ Fin del Ejemplo #06")
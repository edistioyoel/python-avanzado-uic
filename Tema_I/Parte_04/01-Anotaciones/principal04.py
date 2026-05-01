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
# Ejemplo #04: Protocol y Subtipado Estructural — Duck typing con seguridad estática
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# Protocol permite definir contratos de comportamiento sin requerir herencia explícita.
# → Python valida que la clase implemente los métodos/atributos requeridos (subtipado estructural).
# → Se diferencia de ABC (Abstract Base Class), que requiere herencia nominal (class X(ABC)).
# → @runtime_checkable habilita isinstance() en ejecución, pero SOLO verifica existencia de atributos.
# → mypy/pyright verifican firmas y tipos de retorno estáticamente.

from typing import Protocol, runtime_checkable
import math

# =====================================================================================================================
# DEFINICIÓN DE PROTOCOLOS
# =====================================================================================================================

@runtime_checkable
class Dibujable(Protocol):
    """Contrato estructural: cualquier clase con estos métodos cumple el protocolo."""
    def dibujar(self) -> str: ...
    def area(self) -> float: ...

@runtime_checkable
class Cerrable(Protocol):
    """Protocolo común para manejo seguro de recursos."""
    def cerrar(self) -> None: ...
    @property
    def esta_abierto(self) -> bool: ...

# =====================================================================================================================
# CLASES QUE IMPLEMENTAN LOS PROTOCOLOS (SIN HERENCIA EXPLÍCITA)
# =====================================================================================================================

class Circulo:
    def __init__(self, radio: float):
        self.radio: float = radio

    def dibujar(self) -> str:
        return f"⭕ Círculo(r={self.radio})"

    def area(self) -> float:
        return math.pi * self.radio ** 2


class ConexionDB:
    def __init__(self, host: str):
        self.host: str = host
        self._activa: bool = True

    def cerrar(self) -> None:
        self._activa = False
        print(f"  → Conexión a {self.host} cerrada")

    @property
    def esta_abierto(self) -> bool:
        return self._activa

# =====================================================================================================================
# FUNCIONES QUE USAN PROTOCOLOS
# =====================================================================================================================

def renderizar(objeto: Dibujable) -> None:
    """Renderiza cualquier objeto que cumpla el protocolo Dibujable."""
    print(f"  {objeto.dibujar()} | Área: {objeto.area():.2f}")

def cerrar_seguro(recurso: Cerrable) -> None:
    """Cierra recursos de forma segura verificando estado."""
    if recurso.esta_abierto:
        recurso.cerrar()
    else:
        print(f"  → Recurso ya estaba cerrado")

# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    print("📘 Ejemplo #04 — Protocol: Subtipado estructural sin herencia")
    print("─" * 70)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 1: Conformación estructural en runtime
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Uso de objetos que cumplen protocolos")
    print()

    c = Circulo(5.0)
    db = ConexionDB("postgres://localhost:5432")

    renderizar(c)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 2: Verificación runtime con @runtime_checkable
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 2: isinstance() con protocolos")
    print(f"   isinstance(Circulo, Dibujable)  = {isinstance(c, Dibujable)}")
    print(f"   isinstance(ConexionDB, Dibujable) = {isinstance(db, Dibujable)}")  # False
    print(f"   isinstance(ConexionDB, Cerrable)  = {isinstance(db, Cerrable)}")  # True
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 3: Uso seguro con recursos
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 3: Cerrado seguro de recursos")
    cerrar_seguro(db)
    cerrar_seguro(db)  # Ya cerrado
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 4: Error estático vs runtime (límite de @runtime_checkable)
    # ─────────────────────────────────────────────────────────────────────────
    print("⚠️ Caso 4: mypy detecta incumplimiento estructural")
    print("   💡 Python solo verifica existencia de métodos en runtime (@runtime_checkable)")
    print("   💡 mypy SÍ valida firmas, parámetros y tipos de retorno estáticamente")
    print()

    class Incompleto:
        def dibujar(self) -> str:
            return "Falta area()"
        # ❌ No implementa area() -> mypy lo rechaza

    try:
        renderizar(Incompleto())  # type: ignore[arg-type]
        print("   → Python ejecutó (fallará al llamar .area())")
    except Exception as e:
        print(f"   → Error en runtime: {type(e).__name__}: {e}")
    print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ Protocol verifica estructura, no herencia (duck typing seguro).")
    print("   2️⃣ @runtime_checkable permite isinstance(), pero NO valida firmas ni retornos.")
    print("   3️⃣ Use Protocol para desacoplar módulos sin imponer jerarquías.")
    print("   4️⃣ Use ABC cuando requiera herencia obligatoria, estado compartido o mixins.")
    print("   5️⃣ mypy/pyright son su verdadera garantía de contratos de comportamiento.")
    print()
    print("🔗 Recursos:")
    print("   • typing.Protocol: https://docs.python.org/3/library/typing.html#typing.Protocol")
    print("   • PEP 544 – Protocols: https://peps.python.org/pep-0544/")
    print("   • ABC vs Protocol: https://peps.python.org/pep-0544/#comparison-with-abc-abcmeta")
    print("─" * 70)
    print("✅ Fin del Ejemplo #04")
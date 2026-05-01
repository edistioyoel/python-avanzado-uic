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
# Ejemplo #02: Referencias hacia adelante (Forward References) — Evaluación perezosa de anotaciones
# =====================================================================================================================

# 💡 NOTA PARA EL ESTUDIANTE:
# En Python, las anotaciones de tipo se evalúan en el momento de la definición de la función/clase.
# → Si una clase referencia a otra que aún no ha sido definida, se produce NameError.
# → Solución tradicional: usar strings ('NombreClase') para postergar la evaluación.
# → Solución moderna (Python 3.7+): from __future__ import annotations (PEP 563).
# → En Python 3.14+ (PEP 649), la evaluación perezosa será el comportamiento por defecto.


# =====================================================================================================================
# SECCIÓN A: Enfoque tradicional — Forward references con strings
# =====================================================================================================================

class ServicioA:
    """
    Clase que necesita referenciar a ServicioB en sus anotaciones.
    Como ServicioB aún no está definida, usamos una string: 'ServicioB'.
    """

    def obtener_b(self) -> 'ServicioB':  # ← Forward reference con comillas
        """Crea y retorna una instancia de ServicioB."""
        return ServicioB()

    def procesar_con_b(self, b: 'ServicioB') -> str:  # ← También en parámetros
        """Procesa datos usando una instancia externa de ServicioB."""
        return f"Procesado con {b.nombre}"


class ServicioB:
    """Clase referenciada por ServicioA — definida después."""

    def __init__(self, nombre: str = "ServicioB-Default"):
        self.nombre: str = nombre

    # ❌ ERROR COMÚN: @staticmethod NO debe recibir 'self'
    # @staticmethod
    # def utilidad(self):  # ← Esto genera confusión: ¿es estático o de instancia?
    #     return None

    # ✅ CORRECCIÓN: Elegir según la intención
    def utilidad_instancia(self) -> None:  # ← Método de instancia (con self)
        """Requiere una instancia para ejecutarse."""
        print(f"→ Ejecutando en: {self.nombre}")

    @staticmethod
    def utilidad_estatica() -> str:  # ← Método estático (sin self)
        """No requiere instancia ni acceso a atributos de clase."""
        return "Funcionalidad independiente"


# =====================================================================================================================
# SECCIÓN B: Enfoque moderno — from __future__ import annotations (PEP 563)
# =====================================================================================================================
# Descomentar la siguiente línea para activar evaluación perezosa GLOBAL:
# from __future__ import annotations

# ✅ Con PEP 563 activado, YA NO necesitamos comillas en forward references:
#
# class ServicioX:
#     def crear_y(self) -> ServicioY:  # ← Sin comillas, incluso si ServicioY no existe aún
#         return ServicioY()
#
# class ServicioY:
#     def vincular_x(self, x: ServicioX) -> None:  # ← Tampoco aquí
#         pass
#
# 💡 ¿Por qué funciona? Todas las anotaciones se almacenan como strings
#    y se evalúan sólo cuando se accede explícitamente (ej: typing.get_type_hints()).


# =====================================================================================================================
# BLOQUE PRINCIPAL — Demostración pedagógica
# =====================================================================================================================
if __name__ == '__main__':
    print("📘 Ejemplo #02 — Forward References: Strings vs. __future__")
    print("─" * 70)
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 1: Instanciación y uso básico
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 1: Creación de objetos y llamada a métodos")
    a = ServicioA()
    b = a.obtener_b()  # ← Retorna ServicioB() gracias a la forward reference

    print(f"   Instancia B creada: {b.nombre!r}")
    print(f"   Procesamiento: {a.procesar_con_b(b)!r}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 2: Diferencia entre métodos estáticos y de instancia
    # ─────────────────────────────────────────────────────────────────────────
    print("✅ Caso 2: Métodos estáticos vs. de instancia")

    # ✅ Método de instancia: requiere objeto
    b.utilidad_instancia()  # → Ejecutando en: ServicioB-Default

    # ✅ Método estático: se llama desde la clase o instancia
    resultado = ServicioB.utilidad_estatica()
    print(f"   Método estático: {resultado!r}")

    # ⚠️ Error común: intentar pasar 'self' manualmente a un estático
    # ServicioB.utilidad_estatica(b)  # ← TypeError: utilidad_estatica() takes 0 positional arguments
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 3: Introspección de anotaciones — ¿Qué se almacena realmente?
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 3: Contenido crudo de __annotations__")
    print("   💡 Las forward references con strings se almacenan TAL CUAL:")
    print()

    for nombre, valor in ServicioA.obtener_b.__annotations__.items():
        tipo_valor = tipo_annot = type(valor).__name__
        print(f"   → {nombre:8s} : {valor!r:20s} (tipo: {tipo_valor})")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 4: Evaluación real con typing.get_type_hints()
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 4: Resolviendo anotaciones con typing.get_type_hints()")
    print("   💡 Esta función evalúa las strings en el contexto adecuado")
    print()

    from typing import get_type_hints

    try:
        hints = get_type_hints(ServicioA.obtener_b)
        for nombre, tipo_resuelto in hints.items():
            print(f"   → {nombre:8s} : {tipo_resuelto}")
        print("   ✅ ¡Las forward references se resolvieron correctamente!")
    except NameError as e:
        print(f"   ❌ Error al resolver: {e}")
        print("   💡 Esto ocurre si la clase referenciada no está en el namespace global.")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🔹 CASO 5: Comparación con/without __future__ import (demostración conceptual)
    # ─────────────────────────────────────────────────────────────────────────
    print("🔍 Caso 5: Efecto de 'from __future__ import annotations'")
    print("   💡 Sin PEP 563: las anotaciones se evalúan inmediatamente")
    print("   💡 Con PEP 563: todas las anotaciones son strings perezosos")
    print()

    # Mostramos el estado actual (sin __future__)
    print(f"   __annotations__ crudo: {ServicioA.obtener_b.__annotations__}")

    # Si hubiéramos activado PEP 563, veríamos:
    # {'return': 'ServicioB'} → siempre string, incluso para tipos nativos
    # Ej: def f(x: int) -> str → __annotations__ = {'x': 'int', 'return': 'str'}
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # 🧪 BONUS: Detección estática con mypy
    # ─────────────────────────────────────────────────────────────────────────
    print("🧪 Bonus: ¿Qué reportaría mypy?")
    print("   ✅ mypy entiende forward references con o sin strings")
    print("   📋 Ejemplo de error que mypy detectaría:")
    print()
    print("   # Si escribiéramos:")
    print("   def mal_tipado(b: 'ServicioB') -> int:")
    print("       return b.nombre  # ❌ str != int")
    print()
    print("   # mypy reportaría:")
    print("   # error: Incompatible return value type (got \"str\", expected \"int\")  [return-value]")
    print()

    # =================================================================================================================
    # 📋 RESUMEN PARA EL ESTUDIANTE
    # =================================================================================================================
    print("📌 Puntos clave para recordar:")
    print("   1️⃣ Use 'NombreClase' (con comillas) para forward references en Python <3.7")
    print("   2️⃣ Prefiera 'from __future__ import annotations' en proyectos nuevos (PEP 563)")
    print("   3️⃣ @staticmethod NO recibe 'self'; si necesita self, no use el decorador")
    print("   4️⃣ __annotations__ almacena strings; get_type_hints() las resuelve")
    print("   5️⃣ mypy/pyright manejan forward references automáticamente")
    print()
    print("🔗 Recursos:")
    print("   • PEP 563 – Postponed Evaluation: https://peps.python.org/pep-0563/")
    print("   • PEP 649 – Lazy evaluation (3.14+): https://peps.python.org/pep-0649/")
    print("   • typing.get_type_hints(): https://docs.python.org/3/library/typing.html#typing.get_type_hints")
    print("─" * 70)
    print("✅ Fin del Ejemplo #02")
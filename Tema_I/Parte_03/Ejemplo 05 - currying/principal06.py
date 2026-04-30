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
# Propósito: Separar responsabilidades (OOP para datos/validación, FP para flujos) y demostrar especialización
# progresiva + aplicación masiva con currying.
# =====================================================================================================================

import inspect
from functools import wraps
from typing import Callable, Any, Optional


# -----------------------------------------------------------------------------
# 🔹 SECCIÓN 1: MODELO DE DATOS
# -----------------------------------------------------------------------------
class Producto:
    def __init__(self, nombre: str, precio_base: float,
                 precio_promo: Optional[float] = None,
                 precio_mayoreo: Optional[float] = None):
        if precio_base <= 0: raise ValueError("precio_base > 0")
        if precio_promo is not None and precio_promo <= 0: raise ValueError("precio_promo > 0")
        if precio_mayoreo is not None and precio_mayoreo <= 0: raise ValueError("precio_mayoreo > 0")

        self.nombre = nombre
        self.precio_base = precio_base
        self.precio_promo = precio_promo
        self.precio_mayoreo = precio_mayoreo

    def tiene_precio(self, tipo: str) -> bool:
        if tipo == "base": return True
        if tipo == "promo": return self.precio_promo is not None
        if tipo == "mayoreo": return self.precio_mayoreo is not None
        return False

    def obtener_precio(self, tipo: str) -> float:
        if tipo == "base": return self.precio_base
        if tipo == "promo":
            if self.precio_promo is None: raise ValueError(f"{self.nombre} no tiene precio 'promo'")
            return self.precio_promo
        if tipo == "mayoreo":
            if self.precio_mayoreo is None: raise ValueError(f"{self.nombre} no tiene precio 'mayoreo'")
            return self.precio_mayoreo
        raise ValueError(f"Tipo '{tipo}' no reconocido")

    def __repr__(self) -> str:
        return f"Producto('{self.nombre}')"


# -----------------------------------------------------------------------------
# 🔹 SECCIÓN 2: DECORADOR @curry (Didáctico)
# -----------------------------------------------------------------------------
def curry(func: Callable[..., Any]) -> Callable[..., Any]:
    sig = inspect.signature(func)
    total_params = len(sig.parameters)

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        if len(args) + len(kwargs) >= total_params:
            return func(*args, **kwargs)
        return lambda *new_args, **new_kwargs: wrapper(*args, *new_args, **{**kwargs, **new_kwargs})

    return wrapper


# -----------------------------------------------------------------------------
# 🔹 SECCIÓN 3: FUNCIÓN CURRIED (Lógica pura)
# 🔍 AQUÍ OCURRE EL CURRING: cada () devuelve una función hasta completar 4 args
# -----------------------------------------------------------------------------
@curry
def calcular_precio_final(tipo_precio: str, iva: float, descuento: float, producto: Producto) -> float:
    base = producto.obtener_precio(tipo_precio)
    con_descuento = base * (1 - descuento)
    con_iva = con_descuento * (1 + iva)
    return round(con_iva, 2)


# ==============================================================================
# 🚀 EJECUCIÓN DEMOSTRATIVA CON SALIDA DETALLADA
# ==============================================================================
if __name__ == "__main__":
    carrito = [
        Producto("Laptop Gamer", precio_base=1200.0, precio_promo=1050.0, precio_mayoreo=950.0),
        Producto("Monitor 4K", precio_base=450.0, precio_promo=420.0),
        Producto("Teclado Mecánico", precio_base=120.0, precio_mayoreo=95.0)
    ]

    # 🔥 CURRING EN ACCIÓN: Creamos políticas reutilizables
    politica_navidad = calcular_precio_final("promo")(0.21)(0.05)  # Promo + IVA 21% - 5%
    politica_mayoreo = calcular_precio_final("mayoreo")(0.16)(0.0)  # Mayoreo + IVA 16% sin desc

    print("=" * 65)
    print("🛒 REPORTE DE PRECIOS FINAL POR PRODUCTO Y POLÍTICA")
    print("=" * 65)

    for prod in carrito:
        print(f"\n📦 {prod.nombre}")
        print(
            f"   💰 Precios registrados: Base={prod.precio_base:.2f} | Promo={prod.precio_promo or 'N/A'} | Mayor={prod.precio_mayoreo or 'N/A'}")

        # Aplicamos las políticas curried solo si el producto las soporta
        if prod.tiene_precio("promo"):
            final_nav = politica_navidad(prod)
            print(f"   🎄 [Navidad] Promo + IVA 21% - 5%  →  ✅ {final_nav:.2f} €")

        if prod.tiene_precio("mayoreo"):
            final_may = politica_mayoreo(prod)
            print(f"   📦 [Mayorista] Mayoreo + IVA 16%   →  ✅ {final_may:.2f} €")

        print("-" * 65)

    print("\n💡 NOTA PEDAGÓGICA: Las variables 'politica_navidad' y 'politica_mayoreo'")
    print("   son funciones parciales listas para usar con map(), filtros o pipelines.")
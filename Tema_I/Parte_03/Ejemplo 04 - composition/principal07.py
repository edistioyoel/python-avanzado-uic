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
# NOTA PARA EL ESTUDIANTE:
# ------------------------
# Este código demuestra cómo encadenar funciones que requieren múltiples argumentos
# nombrados dentro de un pipeline funcional puro. Observa cómo:
#   1. Se usa un diccionario simple como "contexto compartido" que fluye entre etapas.
#   2. functools.partial adapta funciones complejas a firmas unarias compatibles con compose/pipe.
#   3. El manejo de errores es NO BLOQUEANTE: el pipeline sigue ejecutándose y acumula fallos.
#   4. compose y pipe son intercambiables invirtiendo el orden de declaración.
# ================================================================================

import random
import json
from datetime import datetime, timedelta
from functools import partial
from typing import Dict, Any, Callable, List, Optional


# ==============================================================================
# 1. MECANISMOS DE COMPOSICIÓN (COMPOSE & PIPE)
# ==============================================================================

def compose(*functions: Callable[[Dict], Dict]) -> Callable[[Dict], Dict]:
    """
    Crea una función compuesta que aplica otras funciones de DERECHA a IZQUIERDA.

    Equivale a la notación matemática: (f ∘ g ∘ h)(x) = f(g(h(x)))

    Args:
        *functions: Funciones que reciben y devuelven un dict (contexto).

    Returns:
        Una nueva función que aplica las etapas en orden inverso.

    Nota pedagógica:
        - Ideal para equipos con formación matemática o teórica.
        - El orden de lectura es contraintuitivo para principiantes.
    """

    def wrapper(ctx: Dict) -> Dict:
        res = ctx
        # reversed() garantiza que la última función pasada se ejecute primero
        for f in reversed(functions):
            res = f(res)
        return res

    return wrapper


def pipe(*functions: Callable[[Dict], Dict]) -> Callable[[Dict], Dict]:
    """
    Crea una función pipeline que aplica otras funciones de IZQUIERDA a DERECHA.

    Equivale a un flujo de datos lineal: pipe(f, g, h)(x) → h(g(f(x)))

    Args:
        *functions: Funciones que reciben y devuelven un dict (contexto).

    Returns:
        Una nueva función que aplica las etapas en el orden declarado.

    Nota pedagógica:
        - Estándar en ingeniería de datos, ETL y entornos empresariales.
        - Sigue el flujo natural de lectura (como una tubería o tubería de agua).
    """

    def wrapper(ctx: Dict) -> Dict:
        res = ctx
        # Se ejecutan en el orden exacto en que fueron declaradas
        for f in functions:
            res = f(res)
        return res

    return wrapper


# ==============================================================================
# 2. GENERADOR DE DATOS (500 INSTANCIAS DE PRUEBA)
# ==============================================================================

def generar_datos_prueba(n: int = 500) -> List[Dict[str, Any]]:
    """
    Genera un dataset sintético de transacciones e-commerce para pruebas.

    Simula datos reales: fechas, categorías, precios, cantidades, descuentos y estados.
    Introduce deliberadamente ruido (valores nulos y negativos) para probar la robustez
    del pipeline.

    Args:
        n: Número de registros a generar. Por defecto 500.

    Returns:
        Lista de diccionarios, cada uno representando una transacción.
    """
    categorias = ["Electrónica", "Ropa", "Hogar", "Deportes", "Libros"]
    estados = ["completada", "cancelada", "pendiente", "reembolsada"]
    base_date = datetime(2024, 1, 1)

    datos = []
    for i in range(n):
        fecha = base_date + timedelta(days=random.randint(0, 364))
        precio = round(random.uniform(10.0, 500.0), 2)
        cantidad = random.randint(1, 10)
        descuento = random.choice([None, round(random.uniform(0.05, 0.30), 2)])

        # 🔍 SIMULACIÓN DE DATOS SUCIOS (para probar manejo de errores)
        if random.random() < 0.10:  # 10% de precios nulos
            precio = None
        if random.random() < 0.05:  # 5% de cantidades negativas (errores de sistema)
            cantidad = -abs(cantidad)

        datos.append({
            "id": f"TXN-{i + 1:04d}",
            "fecha": fecha.strftime("%Y-%m-%d"),
            "categoria": random.choice(categorias),
            "precio": precio,
            "cantidad": cantidad,
            "descuento": descuento,
            "estado": random.choice(estados)
        })
    return datos


# ==============================================================================
# 3. FUNCIONES DEL PIPELINE (ETAPAS DE PROCESAMIENTO)
# ==============================================================================

def filtrar_ventas(
        ctx: Dict[str, Any],
        fecha_inicio: str,
        fecha_fin: str,
        categoria_filtro: str,
        estados_validos: List[str]) -> Dict[str, Any]:
    """
    Etapa 1: Filtra el contexto por rango de fechas, categoría y estado.

    Args:
        ctx: Diccionario de contexto con clave "datos".
        fecha_inicio: Límite inferior de fecha (formato YYYY-MM-DD).
        fecha_fin: Límite superior de fecha.
        categoria_filtro: Categoría a mantener.
        estados_validos: Lista de estados aceptables.

    Returns:
        ctx actualizado con "datos_filtrados" y "etapa".
    """
    try:
        raw = ctx.get("datos", [])
        filtradas = [
            r for r in raw
            if fecha_inicio <= r.get("fecha", "") <= fecha_fin
               and r.get("categoria") == categoria_filtro
               and r.get("estado") in estados_validos
        ]
        ctx["datos_filtrados"] = filtradas
        ctx["etapa"] = "1_filtrado"
    except Exception as e:
        # ⚠️ PATRÓN CLAVE: Error no bloqueante. Se registra y el pipeline continúa.
        ctx.setdefault("errores", []).append(f"[ETAPA 1] Error en filtrado: {str(e)}")
    return ctx


def limpiar_datos(
        ctx: Dict[str, Any],
        estrategia_nulos: str = "omitir",
        columnas_numericas: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Etapa 2: Sanea valores nulos/negativos en columnas numéricas.

    Args:
        ctx: Contexto con "datos_filtrados".
        estrategia_nulos: "omitir" (descarta fila) o "cero" (reemplaza por 0.0).
        columnas_numericas: Lista de columnas a validar.

    Returns:
        ctx actualizado con "datos_limpios".
    """
    try:
        if columnas_numericas is None:
            columnas_numericas = ["precio", "cantidad"]

        datos = ctx.get("datos_filtrados", [])
        limpias = []

        for r in datos:
            registro = r.copy()
            valido = True
            for col in columnas_numericas:
                val = registro.get(col)
                # Regla de negocio: nulos o negativos son inválidos
                if val is None or (isinstance(val, (int, float)) and val < 0):
                    if estrategia_nulos == "cero":
                        registro[col] = 0.0
                    else:
                        valido = False
                        break
            if valido:
                limpias.append(registro)

        ctx["datos_limpios"] = limpias
        ctx["etapa"] = "2_limpieza"
    except Exception as e:
        ctx.setdefault("errores", []).append(f"[ETAPA 2] Error en limpieza: {str(e)}")
    return ctx


def calcular_kpis(
        ctx: Dict[str, Any],
        moneda: str = "USD",
        tasa_impuesto: float = 0.10,
        metricas: Optional[List[str]] = None ) -> Dict[str, Any]:
    """
    Etapa 3: Calcula indicadores clave sobre los datos ya limpios.

    Args:
        ctx: Contexto con "datos_limpios".
        moneda: Código de moneda para el reporte.
        tasa_impuesto: IVA/impuesto aplicado.
        metricas: Lista de KPIs a generar.

    Returns:
        ctx actualizado con "kpis".
    """
    try:
        if metricas is None:
            metricas = ["total_ventas", "ticket_promedio", "iva_recaudado"]

        datos = ctx.get("datos_limpios", [])

        if not datos:
            ctx["kpis"] = {m: 0 for m in metricas}
        else:
            # Cálculo: precio * cantidad * (1 - descuento)
            ventas_neta = sum(
                r["precio"] * r["cantidad"] * (1 - (r.get("descuento") or 0))
                for r in datos
            )
            ctx["kpis"] = {
                "total_ventas": round(ventas_neta, 2),
                "ticket_promedio": round(ventas_neta / len(datos), 2),
                "iva_recaudado": round(ventas_neta * tasa_impuesto, 2)
            }
            # Filtrar solo las métricas solicitadas
            ctx["kpis"] = {k: v for k, v in ctx["kpis"].items() if k in metricas}

        ctx["kpis"]["moneda"] = moneda
        ctx["etapa"] = "3_calculo_kpis"
    except Exception as e:
        ctx.setdefault("errores", []).append(f"[ETAPA 3] Error en KPIs: {str(e)}")
    return ctx


def generar_reporte(
        ctx: Dict[str, Any],
        formato: str = "dict",
        ruta: str = "reporte_salida.json" ) -> Dict[str, Any]:
    """
    Etapa 4: Serializa y empaqueta el contexto final para entrega.

    Args:
        ctx: Contexto con "kpis", "datos_limpios", "errores".
        formato: "dict" o "json".
        ruta: Nombre del archivo de salida (simulado).

    Returns:
        ctx actualizado con "reporte" y "ruta_salida".
    """
    try:
        reporte = {
            "metadata": {
                "generado": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "version": "1.0.0",
                "pipeline": "compose_vs_pipe_demo"
            },
            "kpis": ctx.get("kpis", {}),
            "registros_procesados": len(ctx.get("datos_limpios", [])),
            "errores": ctx.get("errores", [])
        }

        ctx["reporte"] = json.dumps(reporte, indent=2, ensure_ascii=False) if formato == "json" else reporte
        ctx["ruta_salida"] = ruta
        ctx["etapa"] = "4_exportacion"
    except Exception as e:
        ctx.setdefault("errores", []).append(f"[ETAPA 4] Error al generar reporte: {str(e)}")
    return ctx


# ==============================================================================
# 4. EJECUCIÓN Y COMPARACIÓN (PIPE vs COMPOSE)
# ==============================================================================

if __name__ == "__main__":
    print("🔍 INICIANDO DEMOSTRACIÓN: COMPOSICIÓN DE FUNCIONES EN PYTHON\n")

    # 📋 CONFIGURACIÓN EXTERNA (simula variables de entorno, UI o DB)
    config = {
        "fecha_inicio": "2024-03-01",
        "fecha_fin": "2024-12-31",
        "categoria_filtro": "Electrónica",
        "estados_validos": ["completada", "pendiente"],
        "estrategia_nulos": "cero",
        "columnas_numericas": ["precio", "cantidad"],
        "moneda": "USD",
        "tasa_impuesto": 0.16,
        "metricas": ["total_ventas", "ticket_promedio", "iva_recaudado"],
        "formato": "dict",
        "ruta": "output_analisis.json"
    }

    # 🔧 ADAPTACIÓN A PIPELINE: partial fija los kwargs, dejando solo `ctx` como argumento
    # Esto convierte funciones N-arias en UNARIAS, requisito para compose/pipe puros.
    paso_1 = partial(filtrar_ventas,
                     **{k: config[k] for k in ["fecha_inicio", "fecha_fin", "categoria_filtro", "estados_validos"]})
    paso_2 = partial(limpiar_datos, estrategia_nulos=config["estrategia_nulos"],
                     columnas_numericas=config["columnas_numericas"])
    paso_3 = partial(calcular_kpis, moneda=config["moneda"], tasa_impuesto=config["tasa_impuesto"],
                     metricas=config["metricas"])
    paso_4 = partial(generar_reporte, formato=config["formato"], ruta=config["ruta"])

    # 📦 CONTEXTO INICIAL (contenedor de estado mutable que fluye por el pipeline)
    ctx_inicial = {
        "datos": generar_datos_prueba(n=500),
        "errores": [],
        "timestamp_inicio": datetime.now().isoformat()
    }

    # 🔄 EJECUCIÓN CON PIPE (Orden natural: izq → der)
    print("🚀 EJECUTANDO CON `pipe()` (flujo de datos natural)...")
    pipeline_pipe = pipe(paso_1, paso_2, paso_3, paso_4)
    ctx_pipe = pipeline_pipe(ctx_inicial.copy())

    print(f"  ✅ Etapa final alcanzada: {ctx_pipe['etapa']}")
    print(f"  📊 KPIs calculados: {ctx_pipe.get('kpis', {})}")
    print(f"  🗑️ Registros descartados: {len(ctx_inicial['datos']) - len(ctx_pipe.get('datos_limpios', []))}")
    print(f"  ⚠️ Errores capturados (no bloqueantes): {len(ctx_pipe.get('errores', []))}")
    print("-" * 60)

    # 🔁 EJECUCIÓN CON COMPOSE (Orden matemático: der → izq)
    # NOTA: Para obtener el MISMO resultado lógico, se invierte el orden de declaración.
    print("🔁 EJECUTANDO CON `compose()` (notación matemática)...")
    pipeline_compose = compose(paso_4, paso_3, paso_2, paso_1)  # ⚠️ Orden invertido explícitamente
    ctx_compose = pipeline_compose(ctx_inicial.copy())

    print(f"  ✅ Etapa final alcanzada: {ctx_compose['etapa']}")
    print(f"  📊 KPIs calculados: {ctx_compose.get('kpis', {})}")
    print(f"  ⚠️ Errores capturados (no bloqueantes): {len(ctx_compose.get('errores', []))}")
    print("-" * 60)

    # 💡 CONCLUSIÓN PEDAGÓGICA
    print("📌 CONCLUSIÓN DEL EJEMPLO:")
    print("   • Ambos patrones producen el MISMO resultado.")
    print("   • `pipe` se declara en orden de ejecución (ideal para ETL/Datos).")
    print("   • `compose` se declara en orden inverso (ideal para FP/Matemáticas).")
    print("   • `partial` es la clave para usar funciones complejas en pipelines puros.")
    print("   • El manejo de errores NO BLOQUEANTE garantiza resiliencia en producción.")
    print("   • Todo funciona con la librería estándar. Sin dependencias externas.")

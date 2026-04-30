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
# ✅ CORRECCIONES APLICADAS:
#   1. fibonacci() definida en setup para timeit (evita ImportError desde __main__)
#   2. run_single_measurement() usa callables en lugar de strings (evita problemas de scope con métodos de clase)
#   3. Todos los algoritmos trabajan sobre copias de datos (evita efectos secundarios en benchmarking)
# =====================================================================================================================

# *********************************************************************************************************************
# Ejemplo Integrador: Benchmarking Completo de Algoritmos de Ordenamiento
# ---------------------------------------------------------------------------------------------------------------------
#
# Introducción al Módulo timeit
#
# El módulo timeit es una herramienta fundamental para medir el tiempo de ejecución de  pequeños fragmentos de código
# Python. Su  propósito  principal  es  proporcionar  mediciones  precisas  y  confiables del  rendimiento,  evitando
# interferencias comunes en las mediciones de tiempo.
#
# Objetivo Principal:
# -------------------
#     Medir con precisión el tiempo de ejecución de fragmentos de código para comparar diferentes implementaciones o
#     algoritmos.
#
# Funciones Principales:
# ----------------------
#     timeit.timeit(): Mide la ejecución de una declaración específica un número determinado de veces
#     timeit.repeat(): Ejecuta múltiples repeticiones y devuelve una lista con todos los tiempos medidos
#     Clase Timer: Permite reutilizar configuraciones de medicion
#
# Características Claves:
# -----------------------
#     Elimina interferencias del entorno durante las mediciones
#     Proporciona resultados más precisos que time.time()
#     Soporta múltiples repeticiones para estadística robusta
#     Permite configuración avanzada mediante parámetros de setup
#
# Resumen de Características y Funciones
# --------------------------------------
#
# Función Principal: timeit.timeit()
#     Mide una única medición del tiempo de ejecución
#     Ideal para mediciones simples o cuando no necesitas múltiples repeticiones
#
# Función Secundaria: timeit.repeat()
#     Ejecuta el código múltiples veces y devuelve todos los tiempos
#     Útil para estadística robusta y reducir variabilidad
#     Retorna una lista con todos los resultados obtenidos
#
# Clase Relacionada: timeit.Timer
#     Permite crear objetos reutilizables
#     Útil cuando necesitas hacer múltiples mediciones del mismo código
#     Mejora el rendimiento si estás usando el mismo código varias veces
#
# Casos de Uso Principales:
#     Benchmarking de Algoritmos: Comparar eficiencia entre diferentes implementaciones
#     Optimización de Código: Identificar cuellos de botella en funciones específicas
#     Comparación de Métodos: Evaluar rendimiento entre distintas técnicas o librerías
#     Pruebas Unitarias: Medir tiempos de ejecución para garantizar ciertos límites
#
# Ventajas sobre time.time():
#     Menos interferencia del sistema operativo
#     Resultados más precisos y consistentes
#     Manejo automático de la medición de tiempo
#     Soporte nativo para múltiples repeticiones
#
# Esta  implementación  completa  demuestra  cómo  usar  todas  las  funciones principales de timeit en combinación,
# proporcionando una base sólida para benchmarking profesional de código Python.
#
# *********************************************************************************************************************


import timeit
import random
import statistics
from collections import defaultdict


class SortingBenchmark:
    """
    Clase para benchmarking de algoritmos de ordenamiento.

    Esta clase encapsula múltiples algoritmos de ordenamiento y proporciona
    métodos para medir su rendimiento usando el módulo timeit de Python.
    """

    def __init__(self):
        """Inicializa el benchmark con los algoritmos disponibles"""

        # Diccionario que mapea nombres de algoritmos a sus implementaciones
        # ✅ NOTA: Los valores son referencias a métodos de instancia (self)
        self.algorithms = {
            'bubble_sort_iterative': self.bubble_sort_iterative,
            'quick_sort_recursive': self.quick_sort_recursive,
            'merge_sort_recursive': self.merge_sort_recursive,
            'heap_sort': self.heap_sort,
            'insertion_sort': self.insertion_sort,
            'selection_sort': self.selection_sort
        }

    def bubble_sort_iterative(self, arr):
        """
        Algoritmo de ordenamiento burbuja iterativo.
        Complejidad: O(n²) en peor y promedio, O(n) en mejor caso.
        """
        # Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()
        n = len(arr)
        for i in range(n):
            swapped = False  # Optimización: detectar si ya está ordenado
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr

    def quick_sort_recursive(self, arr):
        """
        Algoritmo de ordenamiento rápido recursivo.
        Complejidad: O(n log n) promedio, O(n²) peor caso.
        """
        # Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return self.quick_sort_recursive(left) + middle + self.quick_sort_recursive(right)

    def merge_sort_recursive(self, arr):
        """
        Algoritmo de ordenamiento merge sort recursivo.
        Complejidad: O(n log n) en todos los casos.
        """
        # Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self.merge_sort_recursive(arr[:mid])
        right = self.merge_sort_recursive(arr[mid:])

        return self._merge(left, right)

    def _merge(self, left, right):
        """Función auxiliar para merge sort - combina dos listas ordenadas"""
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def heap_sort(self, arr):
        """
        Algoritmo de ordenamiento heap sort.
        Complejidad: O(n log n) en todos los casos.
        """
        # Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()

        def heapify(arr, n, i):
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and arr[left] > arr[largest]:
                largest = left

            if right < n and arr[right] > arr[largest]:
                largest = right

            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(arr, n, largest)

        n = len(arr)

        # Construir heap máximo
        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)

        # Extraer elementos uno por uno
        for i in range(n - 1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]
            heapify(arr, i, 0)

        return arr

    def insertion_sort(self, arr):
        """
        Algoritmo de ordenamiento por inserción.
        Complejidad: O(n²) peor/promedio, O(n) mejor caso.
        """
        #  Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    def selection_sort(self, arr):
        """
        Algoritmo de ordenamiento por selección.
        Complejidad: O(n²) en todos los casos.
        """
        # Trabajar sobre copia para evitar efectos secundarios
        arr = arr.copy()
        for i in range(len(arr)):
            min_idx = i
            for j in range(i + 1, len(arr)):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    def generate_test_data(self, size, scenario):
        """
        Genera datos de prueba según el escenario especificado.

        Args:
            size (int): Tamaño de la lista a generar
            scenario (str): Tipo de escenario ('random', 'sorted', 'reverse_sorted', 'nearly_sorted')

        Returns:
            list: Lista de enteros según el escenario
        """
        if scenario == 'random':
            return [random.randint(1, 1000) for _ in range(size)]
        elif scenario == 'sorted':
            return list(range(size))
        elif scenario == 'reverse_sorted':
            return list(range(size, 0, -1))
        elif scenario == 'nearly_sorted':
            arr = list(range(size))
            # Intercambiar algunos elementos aleatoriamente (10% del tamaño)
            for _ in range(size // 10):
                i, j = random.randint(0, size - 1), random.randint(0, size - 1)
                arr[i], arr[j] = arr[j], arr[i]
            return arr
        else:
            # Por defecto, generar datos aleatorios
            return [random.randint(1, 1000) for _ in range(size)]

    def run_single_measurement(self, alg_name, test_data, number=10):
        """
        Ejecuta una única medición del tiempo de ejecución.

        Usa callable en lugar de string para evitar
        problemas de importación desde __main__ con métodos de instancia.

        Args:
            alg_name (str): Nombre del algoritmo en el diccionario self.algorithms
            test_data (list): Datos de prueba a ordenar
            number (int): Número de ejecuciones para promediar

        Returns:
            float: Tiempo promedio de ejecución en segundos
        """
        # Verificar que la función exista
        if alg_name not in self.algorithms:
            raise ValueError(f"Algoritmo '{alg_name}' no encontrado")

        # Obtener la referencia al méthodo desde el diccionario
        func = self.algorithms[alg_name]

        # Wrapper que garantiza datos frescos en cada iteración
        # Esto evita que un algoritmo modifique los datos y afecte mediciones posteriores
        def wrapper():
            # Copia superficial es suficiente para listas de enteros
            data_copy = test_data.copy() if isinstance(test_data, list) else test_data
            return func(data_copy)

        try:
            # timeit acepta callables sin argumentos directamente
            # Esto elimina la necesidad de setup='from __main__ import ...'
            execution_time = timeit.timeit(wrapper, number=number)

            # Retornar el tiempo promedio por ejecución
            return execution_time / number if number > 0 else execution_time

        except Exception as e:
            print(f"⚠️ Error al medir {alg_name}: {e}")
            return float('inf')

    def benchmark_single_algorithm(self, alg_name, test_data, repeat=3, number=10):
        """
        Realiza múltiples mediciones para un algoritmo y calcula estadísticas.

        Args:
            alg_name (str): Nombre del algoritmo
            test_data (list): Datos de prueba
            repeat (int): Número de repeticiones del benchmark
            number (int): Número de ejecuciones por repetición

        Returns:
            dict: Diccionario con métricas estadísticas o None si hay error
        """
        times = []
        for _ in range(repeat):
            try:
                single_time = self.run_single_measurement(alg_name, test_data, number)
                if single_time != float('inf'):
                    times.append(single_time)
            except Exception as e:
                print(f"⚠️ Error en {alg_name}: {e}")
                continue

        if not times:
            return None

        # Calcular estadísticas descriptivas
        return {
            'mean_repeated': statistics.mean(times) if len(times) > 1 else times[0],
            'min_repeated': min(times),
            'max_repeated': max(times),
            'std_deviation': statistics.stdev(times) if len(times) > 1 else 0,
            'times_list': times  # Útil para análisis posterior o gráficos
        }

    def benchmark_all_combinations(self, test_sizes, test_scenarios):
        """
        Realiza benchmarking para todas las combinaciones de tamaños y escenarios.

        Args:
            test_sizes (list): Lista de tamaños de datos a probar
            test_scenarios (list): Lista de escenarios de datos a probar

        Returns:
            dict: Resultados anidados: {size: {scenario: {alg_name: metrics}}}
        """
        results = defaultdict(lambda: defaultdict(dict))

        print("🚀 Iniciando benchmarking...")

        for size in test_sizes:
            print(f"📊 Procesando tamaño {size}...")

            for scenario in test_scenarios:
                print(f"  🎭 Escenario '{scenario}'...")

                # Generar datos de prueba para esta combinación
                test_data = self.generate_test_data(size, scenario)

                # Probar cada algoritmo registrado
                for alg_name in self.algorithms.keys():
                    try:
                        metrics = self.benchmark_single_algorithm(alg_name, test_data, repeat=3, number=10)
                        if metrics is not None:
                            results[size][scenario][alg_name] = metrics
                            print(f"    ✅ {alg_name}: {metrics['mean_repeated']:.6f}s")
                    except Exception as e:
                        print(f"  ❌ Error con {alg_name} en tamaño {size}, escenario {scenario}: {e}")

        return dict(results)


def analyze_results(results):
    """
    Analiza y muestra los resultados del benchmarking de forma estructurada.

    Args:
        results (dict): Resultados del benchmarking (salida de benchmark_all_combinations)
    """
    if not results:
        print("⚠️ No hay datos para analizar")
        return

    print("\n" + "=" * 60)
    print("📈 ANÁLISIS DE RESULTADOS")
    print("=" * 60)

    sizes = list(results.keys())
    scenarios = list(results[sizes[0]].keys()) if sizes else []

    for scenario in scenarios:
        print(f"\n🎭 ESCENARIO: {scenario.upper()}")
        print("-" * 60)

        # Para cada tamaño, identificar el mejor algoritmo
        best_algorithms = {}
        for size in sizes:
            if scenario in results[size]:
                times = [(alg_name, metrics['mean_repeated'])
                         for alg_name, metrics in results[size][scenario].items()]

                if times:  # Solo procesar si hay datos válidos
                    best_alg = min(times, key=lambda x: x[1])
                    best_algorithms[size] = best_alg

        # Mostrar ranking completo por tamaño
        for size in sizes:
            if scenario in results[size]:
                print(f"\n📏 Tamaño de datos: {size} elementos")
                print("   " + "-" * 50)

                # Ordenar algoritmos por tiempo (mejor primero)
                times_with_names = [(alg_name, metrics['mean_repeated'])
                                    for alg_name, metrics in results[size][scenario].items()]
                times_with_names.sort(key=lambda x: x[1])

                for i, (alg_name, time_val) in enumerate(times_with_names, 1):
                    # Marcar el mejor algoritmo con un indicador visual
                    marker = "🏆" if best_algorithms.get(size) == (alg_name, time_val) else "  "
                    print(f"   {marker} {i}. {alg_name:<25} {time_val:.6f}s")


def demonstrate_timeit():
    """Muestra cómo usar timeit con ejemplos básicos y educativos"""

    print("\n" + "=" * 60)
    print("⏱️  FUNCIÓN timeit DE PYTHON - DEMOSTRACIÓN")
    print("=" * 60)
    print()
    print("🎯 Objetivo: Medir el tiempo de ejecución de pequeños fragmentos de código")
    print("📚 Usos comunes:")
    print("   • Benchmarking de algoritmos")
    print("   • Comparación de rendimiento entre implementaciones")
    print("   • Optimización de código crítico")
    print("   • Pruebas de regresión de rendimiento")
    print()

    # Ejemplo básico: ordenar una lista con sorted()
    setup_code = "import random; data = [random.randint(1, 100) for _ in range(100)]"
    code_to_time = "sorted(data)"

    execution_time = timeit.timeit(code_to_time, setup=setup_code, number=1000)
    print(f"📦 Tiempo para ordenar lista de 100 elementos (1000 ejecuciones): {execution_time:.6f}s")

    # Ejemplo con función personalizada
    def my_function():
        return sum(range(100))

    time_taken = timeit.timeit(my_function, number=10000)
    print(f"🔢 Tiempo para ejecutar my_function() 10000 veces: {time_taken:.6f}s")


def demonstrate_timeit_differences():
    """
    Muestra las diferencias entre los métodos de usar timeit.

    fibonacci() definida dentro del string setup para evitar
    ImportError al intentar importar desde __main__ cuando está en scope local.
    """
    print("\n" + "=" * 60)
    print("🔄 DIFERENTES FORMAS DE USAR timeit")
    print("=" * 60)

    # Méhthodo 1: Usando timeit.timeit() directamente con string
    time1 = timeit.timeit('sum(range(100))', number=1000)
    print(f"📌 Método 1 - timeit.timeit() con string: {time1:.6f}s")

    # Méthodo 2: Usando la clase Timer (más flexible para reutilización)
    timer = timeit.Timer('sum(range(100))')
    time2 = timer.timeit(number=1000)
    print(f"📌 Método 2 - Timer.timeit(): {time2:.6f}s")

    # Méthodo 3: Con setup específico para funciones complejas
    # Definir fibonacci() DENTRO del string setup
    setup_fibonacci = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
"""
    time3 = timeit.timeit('fibonacci(20)', setup=setup_fibonacci, number=100)
    print(f"📌 Método 3 - Con setup (fibonacci recursivo): {time3:.6f}s")
    print("   💡 Nota: Fibonacci recursivo es exponencial - ¡cuidado con valores grandes!")


def related_functions():
    """Muestra funciones y módulos relacionados con medición de tiempo"""

    print("\n" + "=" * 60)
    print("🔗 FUNCIONES Y MÓDULOS RELACIONADOS")
    print("=" * 60)

    # Módulo time - básico pero menos preciso
    import time

    start = time.time()
    time.sleep(0.1)  # Simulamos trabajo
    end = time.time()
    print(f"⏰ Usando time.time(): {end - start:.6f}s")
    print("   ⚠️ Menos preciso, susceptible a cambios del reloj del sistema")

    # Módulo perf_counter - alta precisión (recomendado para benchmarking manual)
    import time as time_module

    start = time_module.perf_counter()
    time.sleep(0.1)
    end = time_module.perf_counter()
    print(f"🎯 Usando perf_counter(): {end - start:.6f}s")
    print("   ✅ Más preciso, monotónico, ideal para mediciones cortas")

    # Módulo cProfile - profiling detallado (análisis de llamadas)
    import cProfile

    def sample_function():
        return sum([i ** 2 for i in range(1000)])

    print(f"\n🔍 Ejemplo de cProfile para análisis detallado:")
    print("   cProfile.run('sample_function()')")
    print("   💡 Útil para identificar funciones que consumen más tiempo")


def main():
    """Función principal que orquesta toda la demostración y benchmarking"""

    # 1️⃣ Demostración básica de timeit
    demonstrate_timeit()

    # 2️⃣ Mostrar diferencias entre métodos de timeit
    demonstrate_timeit_differences()

    # 3️⃣ Mostrar funciones relacionadas
    related_functions()

    print("\n" + "=" * 60)
    print("🚀 INICIANDO BENCHMARKING DE ALGORITMOS DE ORDENAMIENTO")
    print("=" * 60)

    # Crear instancia del benchmark
    benchmark = SortingBenchmark()

    # Definir parámetros de prueba (ajustar según necesidades)
    # ⚠️ Para demostración: tamaños pequeños. En producción: aumentar gradualmente
    test_sizes = [100, 500]
    test_scenarios = ['random', 'sorted', 'reverse_sorted']

    try:
        # Ejecutar benchmarking completo
        results = benchmark.benchmark_all_combinations(test_sizes, test_scenarios)

        if results:
            # Analizar y mostrar resultados
            analyze_results(results)

            # Mostrar resumen ejecutivo
            print("\n" + "=" * 60)
            print("📋 RESUMEN FINAL")
            print("=" * 60)
            for size in test_sizes:
                print(f"\n📊 Resultados para tamaño {size} elementos:")
                for scenario in test_scenarios:
                    if scenario in results[size]:
                        algorithms = list(results[size][scenario].keys())
                        print(f"   🎭 Escenario '{scenario}': {len(algorithms)} algoritmos evaluados")

    except KeyboardInterrupt:
        print("\n⚠️ Benchmarking interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante el benchmarking: {e}")
        import traceback
        traceback.print_exc()


# =====================================================================================================================
# FUNCIONES UTILITARIAS ADICIONALES
# =====================================================================================================================

def timer_decorator(func):
    """
    Decorador para medir tiempo de ejecución de cualquier función.

    Uso:
        @timer_decorator
        def mi_funcion():
            # código a medir
            pass
    """

    def wrapper(*args, **kwargs):
        start = timeit.default_timer()
        result = func(*args, **kwargs)
        end = timeit.default_timer()
        print(f"⏱️ {func.__name__} tomó {end - start:.6f}s")
        return result

    return wrapper


def benchmark_function(func, *args, repeat=3):
    """
    Función utilitaria para benchmarkear cualquier función con argumentos.

    Args:
        func: Función a benchmarkear
        *args: Argumentos posicionales para la función
        repeat: Número de repeticiones para promediar

    Returns:
        float: Tiempo promedio de ejecución en segundos
    """
    times = []
    for _ in range(repeat):
        start = timeit.default_timer()
        func(*args)
        end = timeit.default_timer()
        times.append(end - start)

    avg_time = sum(times) / len(times)
    print(f"📊 Promedio de tiempo para {func.__name__}: {avg_time:.6f}s")
    return avg_time


# =====================================================================================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# =====================================================================================================================

if __name__ == "__main__":
    # Ejecutar la función principal solo si se ejecuta como script
    # ✅ Esto permite importar el módulo sin ejecutar el benchmarking automáticamente
    main()
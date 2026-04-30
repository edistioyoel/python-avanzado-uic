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

def explorar_objeto(objeto, mostrar_privados=False):
    """
    Explora las propiedades y métodos de un objeto de forma clara

    Args:
        objeto: cualquier objeto Python
        mostrar_privados: si True muestra también métodos privados (con _)

    Returns:
        None - imprime información organizada
    """
    print(f"🔍 Explorando objeto: {type(objeto).__name__}")
    print("=" * 50)

    # Obtener todos los atributos y métodos
    atributos = dir(objeto)

    if not mostrar_privados:
        # Filtrar métodos privados (que comienzan con _)
        atributos = [attr for attr in atributos if not attr.startswith('_')]

    # Separar métodos de atributos
    metodos = []
    atributos_publicos = []

    for attr in atributos:
        try:
            valor = getattr(objeto, attr)
            if callable(valor):
                metodos.append(attr)
            else:
                atributos_publicos.append(attr)
        except:
            # Algunos atributos pueden lanzar errores
            continue

    print(f"📄 Atributos públicos: {len(atributos_publicos)}")
    for attr in sorted(atributos_publicos):
        try:
            valor = getattr(objeto, attr)
            tipo = type(valor).__name__
            if len(str(valor)) > 50:
                valor = str(valor)[:50] + "..."
            print(f"   {attr}: {tipo} = {valor}")
        except:
            print(f"   {attr}: (no se puede acceder)")

    print(f"\n⚙️ Métodos: {len(metodos)}")
    for metodo in sorted(metodos):
        try:
            # Intentar obtener la firma del méthod
            import inspect
            sig = str(inspect.signature(getattr(objeto, metodo)))
            print(f"   {metodo}{sig}")
        except:
            print(f"   {metodo}()")

    print("\n" + "=" * 50)


# Programa principal

if __name__ == '__main__':

    # 1. Explorar una lista
    print("=== EXPLORANDO UNA LISTA ===")
    mi_lista = [1, 2, 3, "hola"]
    explorar_objeto(mi_lista)

    # 2. Explorar un string
    print("\n=== EXPLORANDO UN STRING ===")
    mi_string = "Hola Mundo"
    explorar_objeto(mi_string)

    # 3. Explorar un diccionario
    print("\n=== EXPLORANDO UN DICCIONARIO ===")
    mi_dict = {"nombre": "Juan", "edad": 25}
    explorar_objeto(mi_dict)

    # 4. Explorar el módulo math (con privados)
    print("\n=== EXPLORANDO EL MÓDULO MATH ===")
    import math

    explorar_objeto(math, mostrar_privados=True)

# El fin...

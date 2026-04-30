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

# Decorador que connvierte una función con multiples argumentos
# en una función de argumento unico
def curry(func):
    curry.__curried_func_name__ = func.__name__
    f_args, f_kwargs = [], {}

    def f(*args, **kwargs):
        nonlocal f_args, f_kwargs
        if args or kwargs:
            f_args += args
            f_kwargs.update(kwargs)
            return f
        else:
            result = func(*f_args, *f_kwargs)
            f_args, f_kwargs = [], {}
            return result

    return f

def curry_con_print(func):

    # Guardar el nombre de la funcion que se decora
    curry.__curried_func_name__ = func.__name__
    # Creando variables interiores
    f_args, f_kwargs = [], {}

    def f(*args, **kwargs):

        # Se hace referencia a las variables declaradas a
        # nivel de la función
        nonlocal f_args, f_kwargs

        # Si hay argumentos
        if args or kwargs:
            # Se llama a la funcion
            print("Llamando a la función currificada:")
            print("args: ", args, "kwargs: ", kwargs)

            # Se actualizan los argumentos
            f_args += args
            f_kwargs.update(kwargs)

            # Estos son nuevos
            print("Currificando los valores:")
            print("f_args: ", f_args)
            print("f_kwargs:", f_kwargs)
            # Se retorna la nueva funcion
            return f
        else:
            print("Llamando a " + curry.__curried_func_name__ + " con:")
            print(f"{f_args}, {f_kwargs}")
            # Aqui se llama a la funcion
            result = func(*f_args, *f_kwargs)
            # Se limpian los argumentos posicionales y nombrados
            f_args, f_kwargs = [], {}
            # Se devuelve el resultado
            return result

    # Se retorna la funcion
    return f


@curry
# @curry_con_print
def f(*args):
    return sum(args)


if __name__ == '__main__':
    print("Ejemplo # 08.02 - Currying\n")

    # Llamada a la función currificada
    print(f"{f(10)() = }")
    print()

    # Mostrando las funciones (analice que sucede)
    print("Función 'currificada'\n")
    print(f"{f = }")
    print(f"{f(10) = }") # La llamada inicial [10]
    print(f"{f(10)(2) = }") # la segunda llamada [10, 10, 2]
    print(f"{f(10)(2)(20)() = }") # La tercera llamada [10, 10, 2, 10, 2, 20]
    print()

    # Observe la salida y analice...
    print(f"{f(10, 2, 2) = }")
    print(f"{f() = }")

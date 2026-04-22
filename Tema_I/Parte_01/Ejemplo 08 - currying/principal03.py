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

from random import randint


def curry(func):
    # que la funcion asuma el mismo nombre que la funcion
    # a la que se le aplica el decorador
    curry.__curried_func_name__ = func.__name__
    # Crear las variables para los argumentos nombrados y posicionales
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


@curry
def media_aritmetica(*args):
    # Si hay argumentos
    if args:
        # Sumar los argumentos y dividir entre la cantidad
        return sum(args) / len(args)


if __name__ == '__main__':
    print("Ejemplo # 08.03 - Currying\n")
    print()

    # Crear una lista de valores aleatorios entre 0 y 100
    # el tamaño de la lista tambien es aleatorio entre 30 y 100
    l = [randint(0, 100) for i in range(randint(30, 100))]
    print(l)

    # llamando a la funcion media aritmetica para cada valor
    for x in l:
        print(media_aritmetica(x))

    # Cerrando el calculo de la media aritmetica con la última llamas
    print(media_aritmetica())

    # Como se cerro la llamada anterior esta devuelve None
    print(media_aritmetica())

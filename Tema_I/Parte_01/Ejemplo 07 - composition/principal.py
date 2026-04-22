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


# Funciones para convertir de una unidad de distancia a otra

# Constantes

# Sistema metrico decimal
c_metro_pie = 3.280839895
c_centimetros_pulgadas = 0.39370

# Sistema imperial o ingles
c_in_to_ft = 0.08333
c_ft_to_yd = 0.3333

precision = 6


# Funciones de conversion entre unidades de longitud del sistema metrico internacional

def centimetros_to_metros(centimetros):
    """
    Realiza la conversion de centimetros a metros.
    metros: la cantidad de centimetros a convertir a metros.
    Retorna: centimetros / 100, el tipo de retorno es float.
    """
    return round(float(centimetros) / 100.00, precision)


def metros_to_centimetros(metros):
    """
    Realiza la conversion de metros a centimetros.
    metros: la cantidad de metros a convertir a centimetros.
    Retorna: metros * 100, el tipo de retorno es float.
    """
    return round(float(metros) * 100.00, precision)


def metros_to_kilometros(metros):
    """
    Realiza la conversion de metros a kilometros.
    metros: la cantidad de metros a convertir a kilometros.
    Retorna: metros / 1000, el tipo de retorno es float.
    """
    return round(float(metros) / 1000.00, precision)


def kilometros_to_metros(kilometros):
    """
    Realiza la conversion de kilometros a metros.
    metros: la cantidad de kilometros a convertir a metros.
    Retorna: kilometros * 1000, el tipo de retorno es float.
    """
    return round(float(kilometros) * 1000.00, precision)


# Funciones de conversion entre unidades de longitud del sistema ingles o imperial

def pulgadas_to_pies(pulgadas):
    """
    Realiza la conversion de pulgadas a pies.
    metros: la cantidad de pulgadas a convertir a pies.
    Retorna: metros * c_in_to_ft.
    El tipo de retorno es float con 2 lugares despues del punto.
    """
    return round(float(pulgadas) * c_in_to_ft, precision)


def pies_to_yardas(pies):
    """
    Realiza la conversion de pies a yardas.
    metros: la cantidad de pies a convertir en yardas.
    Retorna: metros * c_ft_to_yd.
    El tipo de retorno es float con 2 lugares despues del punto.
    """
    return round(float(pies) * c_ft_to_yd, precision)


# Funciones de conversion del sistema metrico decimal al sistema ingles o imperial

def centimetros_to_pulgadas(centimetros):
    """
    Realiza la conversion de centimetros a pulgadas.
    metros: la cantidad de metros a convertir a pies.
    Retorna: metros * c_centimetros_pulgadas.
    El tipo de retorno es float con 2 lugares despues del punto.
    """
    return round(float(centimetros) * c_centimetros_pulgadas, precision)


def metros_to_pies(metros):
    """
    Realiza la conversion de metros a pies.
    metros: la cantidad de metros a convertir a pies.
    Retorna: metros * 3.28084, el tipo de retorno es float.
    """
    return round(float(metros) * c_metro_pie, precision)


# Funciones de conversion del sistema ingles o imperial al sistema metrico decimal

def compuesta(f, g):
    """
    Recibe dos funciones como argumento y retorna la funcion compuesta.
    h(x) = f(g(x))
    """

    # Funcion interior que representa la compuesta entre f y g
    def fc(x):
        return f(g(x))

    # Retornando la funcion compuesta
    return fc


if __name__ == '__main__':
    print("Ejemplo # 1 - Composicion de funciones")
    print()

    # usando las funciones simples
    print("Funciones simples\n")

    print("Sistema internacional de medidas (metrico decimal)")
    centimetros = 100
    metros = 1000
    print(f"{centimetros} cm equivalen a {centimetros_to_metros(centimetros)} m")
    print(f"{metros} m equivalen a {metros_to_kilometros(metros)} km")
    print()

    print("Sistema imperial o ingles de medidas")
    pulgadas = 1
    pies = 1
    print(f"{pulgadas} in equivalen a {pulgadas_to_pies(pulgadas)} ft")
    print(f"{pies} ft equivalen a {pies_to_yardas(pies)} yd")
    print()

    # Mezclando las unidades
    centimetros = 1
    metros = 1
    print("Del Sistema Internacional de unidades al Sistema ingles o imperial")
    print(f"{centimetros} cm equivalen a {centimetros_to_pulgadas(centimetros)} in")
    print(f"{metros} m equivalen a {metros_to_pies(centimetros)} ft")
    print()

    # Definiendo las funciones compuestas

    # De centimetros se lleva a metros, de metros a kilometros
    centimetros_to_kilometros = compuesta(centimetros_to_metros, metros_to_kilometros)

    # De kilometros se lleva a metros, de metros a centimetros
    kilometros_to_centimetros = compuesta(kilometros_to_metros, metros_to_centimetros)

    # Llevar de kilometros a yardas
    # Se lleva de kilometros a metros, de metros a pies, de pies a yardas
    # No hay una conversion directa, por ello se hace una compuesta intermedia
    kilometros_to_yardas = compuesta(
        compuesta(
            kilometros_to_metros,
            metros_to_pies
        ),
        pies_to_yardas
    )

    print("Funciones compuestas")
    centimetros = 100_000.00
    kilometros = 1
    print(f"{centimetros} cm equivalen a {centimetros_to_kilometros(centimetros)} km")
    print(f"{kilometros} km equivalen a {kilometros_to_centimetros(kilometros):<,.4f} cm")
    print(f"{kilometros} km equivalen a {kilometros_to_yardas(kilometros):<,.4f} yd")

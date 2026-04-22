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

class Trabajador:
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un trabajador"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia, cant_dias, salario_diario):
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__ci = ci
        self.__sexo = sexo
        self.__edad = edad
        self.__anios_experiencia = anios_experiencia
        self.__cant_dias = cant_dias
        self.__salario_diario = salario_diario


class Obrero(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un obrero"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia, cant_dias, salario_diario,
                 es_obrero_calificado):
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__ci = ci
        self.__sexo = sexo
        self.__edad = edad
        self.__anios_experiencia = anios_experiencia
        self.__cant_dias = cant_dias
        self.__salario_diario = salario_diario
        self.__es_obrero_calificado = es_obrero_calificado


class Tecnico(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un técnico"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia, cant_dias, salario_diario, especialidad,
                 es_universitario):
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__ci = ci
        self.__sexo = sexo
        self.__edad = edad
        self.__anios_experiencia = anios_experiencia
        self.__cant_dias = cant_dias
        self.__salario_diario = salario_diario
        self.__especialidad = especialidad
        self.__es_universitario = es_universitario


class Directivo(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un directivo"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia, cant_dias, salario_diario, cargo):
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__ci = ci
        self.__sexo = sexo
        self.__edad = edad
        self.__anios_experiencia = anios_experiencia
        self.__cant_dias = cant_dias
        self.__salario_diario = salario_diario
        self.__cargo = cargo

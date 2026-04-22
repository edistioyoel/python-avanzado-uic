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

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia,
                 cant_dias, salario_diario):
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__ci = ci
        self.__sexo = sexo
        self.__edad = edad
        self.__anios_experiencia = anios_experiencia
        self.__cant_dias = cant_dias
        self.__salario_diario = salario_diario
        print('Se ha construido un objeto Trabajador')

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def apellidos(self):
        return self.__apellidos

    @apellidos.setter
    def apellidos(self, apellidos):
        self.__apellidos = apellidos

    @property
    def ci(self):
        return self.__ci

    @ci.setter
    def ci(self, ci):
        self.__ci = ci

    @property
    def sexo(self):
        return self.__sexo

    @sexo.setter
    def sexo(self, sexo):
        self.__sexo = sexo

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, edad):
        self.__edad = edad

    @property
    def anios_experiencia(self):
        return self.__anios_experiencia

    @anios_experiencia.setter
    def anios_experiencia(self, anios_experiencia):
        self.__anios_experiencia = anios_experiencia

    @property
    def cant_dias(self):
        return self.__cant_dias

    @cant_dias.setter
    def cant_dias(self, cant_dias):
        self.__cant_dias = cant_dias

    @property
    def salario_diario(self):
        return self.__salario_diario

    @salario_diario.setter
    def salario_diario(self, salario_diario):
        self.__salario_diario = salario_diario


class Obrero(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un obrero"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia,
                 cant_dias, salario_diario, es_obrero_calificado):
        super().__init__(nombre, apellidos, ci, sexo, edad, anios_experiencia,
                         cant_dias, salario_diario)
        self.__es_obrero_calificado = es_obrero_calificado
        print('Se ha construido un objeto Obrero')

    @property
    def es_obrero_calificado(self):
        return self.__es_obrero_calificado

    @es_obrero_calificado.setter
    def es_obrero_calificado(self, es_obrero_calificado):
        self.__es_obrero_calificado = es_obrero_calificado


class Tecnico(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un técnico"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia,
                 cant_dias, salario_diario, especialidad, es_universitario):
        super().__init__(nombre, apellidos, ci, sexo, edad, anios_experiencia,
                         cant_dias, salario_diario)
        self.__especialidad = especialidad
        self.__es_universitario = es_universitario
        print('Se ha construido un objeto Tecnico')

    @property
    def especialidad(self):
        return self.__especialidad

    @especialidad.setter
    def especialidad(self, especialidad):
        self.__especialidad = especialidad

    @property
    def es_universitario(self):
        return self.__es_universitario

    @es_universitario.setter
    def es_universitario(self, es_universitario):
        self.__es_universitario = es_universitario


class Directivo(Trabajador):
    """"Esta clase define el prototipo de los objetos
    que almacenan la información de un directivo"""

    def __init__(self, nombre, apellidos, ci, sexo, edad, anios_experiencia,
                 cant_dias, salario_diario, cargo):
        super().__init__(nombre, apellidos, ci, sexo, edad, anios_experiencia,
                         cant_dias, salario_diario)
        self.__cargo = cargo
        print('Se ha construido un objeto Directivo')

    @property
    def cargo(self):
        return self.__cargo

    @cargo.setter
    def cargo(self, cargo):
        self.__cargo = cargo

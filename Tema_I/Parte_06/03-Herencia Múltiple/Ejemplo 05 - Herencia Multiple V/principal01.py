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


class Manager(object):
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    # second parent class


class Employee(object):
    def __init__(self, salary, post):
        self.salary = salary
        self.post = post


class Person(Manager, Employee):
    def __init__(self, name, idnumber, salary, post, points):
        self.points = points
        Manager.__init__(self, name, idnumber)
        Employee.__init__(self, salary, post)
        print(self.salary)


if __name__ == '__main__':
    # Mensaje al usuario
    print("Ejemplo # 05 - Herencia ...")
    print()

    try:
        ins = Person('Rahul', 882016, 75000, 'Assistant Manager', 560)

    except Exception as e:
        print()
        print("Excepción: ", e)

# El fin...

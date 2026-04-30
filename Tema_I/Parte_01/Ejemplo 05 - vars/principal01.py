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


class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_info(self):
        # Usamos vars() para ver todos los atributos del objeto
        print("Atributos del estudiante:")
        for clave, valor in vars(self).items():
            print(f"  {clave}: {valor}")

    def actualizar_datos(self, **kwargs):
        # Actualizamos atributos dinámicamente usando vars()
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

        # Mostramos los cambios
        print("Después de la actualización:")
        for clave, valor in vars(self).items():
            print(f"  {clave}: {valor}")


# Programa principal

if __name__ == '__main__':
    print("Ejemplo # 2 - Uso de la funcion vars()...\n")
    print()

    print("\n=== Ejemplo 2 - Clases y vars() ===")
    estudiante1 = Estudiante("María", 20, "Ingeniería")
    estudiante1.mostrar_info()

    print()
    estudiante1.actualizar_datos(edad=21, carrera="Ciencias de la Computación")

    # También puedes usar vars() para crear objetos dinámicamente
    print("\nCreando estudiante desde diccionario:")
    datos = {'nombre': 'Carlos', 'edad': 19, 'carrera': 'Medicina'}
    estudiante2 = Estudiante(**datos)
    for clave, valor in vars(estudiante2).items():
        print(f"  {clave}: {valor}")

# El fin...

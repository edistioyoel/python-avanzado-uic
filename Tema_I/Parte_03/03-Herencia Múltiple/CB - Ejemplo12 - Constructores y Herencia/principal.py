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

from MisClases.empresa import Directivo
from MisClases.empresa import Obrero
from MisClases.empresa import Tecnico
from MisClases.empresa import Trabajador

# Construyendo objetos
print('-------------------------------------')
trabajador = Trabajador('Pedro', 'Pérez', '80030523456', 'M', 38, 10, 24, 20)
print('Nombre y apellidos:', trabajador.nombre, trabajador.apellidos)
print('-------------------------------------')
obrero = Obrero('Ana', 'García', '81030523456', 'F', 37, 12, 24, 21, True)
print('Nombre y apellidos:', obrero.nombre, obrero.apellidos)
print('-------------------------------------')
tecnico = Tecnico('Juan', 'Pérez', '78030523456', 'M', 40, 15, 24, 22, 'Mecánico', True)
print('Nombre y apellidos:', tecnico.nombre, tecnico.apellidos)
print('-------------------------------------')
directivo = Directivo('Tania', 'Lago', '80020523456', 'F', 38, 12, 24, 23, 'Dtora de RRHH')
print('Nombre y apellidos:', directivo.nombre, directivo.apellidos)
print('-------------------------------------')

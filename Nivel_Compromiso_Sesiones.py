# Nombre del estudiante: Juan Jose Barros Epiayu
# Grupo: 213022A_2201
# Programa: Ingeniería de sistemas
# Código fuente: Autoria propia
#============================================================

# Evaluador de nivel de compromiso de sesiones
# ============================================================

# Clasica el nivel de compromiso de una sesión.
# parámetros: duración (int): duración de la sesión en segundos
#             clics    (int): cantidad de eventos clics registrados
# retorna: str: 'Alto', 'Medio' o 'Bajo' según el nivel de compromiso
def clasificar_compromiso (duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Matriz: [ID Cliente, Duración (segundos), Eventos Clics]
# La siguiente es una matriz con al menos 7 filas con datos de sesiones de prueba
sesiones = [
    [1001, 210, 12], # Clasificación: Alto ──> Duración > 180 y Clics > 8
    [1002, 45, 5],   # Clasificación: Bajo ──> Duración < 60 o Clics < 3
    [1003, 120, 6],  # Clasificación: Medio ──> No cumple con los criterios de Alto ni Bajo
    [1004, 300, 2],  # Clasificación: Bajo ──> Duración < 60 o Clics < 3
    [1005, 90, 9],   # Clasificación: Medio ──> Duración no cumple con Alto ni Bajo, pero Clics > 8
    [1006, 30, 1],   # Clasificación: Bajo ──> Duración < 60 o Clics < 3
    [1007, 190, 9],  # Clasificación: Alto ──> Duración > 180 y Clics > 8
]

# Aquí se genera el informe.
print("========================================================")
print("      INFORME DE NIVEL DE COMPROMISO DE SESIONES")
print("========================================================")
print(f"{'ID Cliente':<14} {'Duracion (s)':<15} {'Clics':<8} {'Nivel'}")
print("--------------------------------------------------------")

# Para procesar cada sesión de la matriz se utiliza esta estructura
# de repetición for.
for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    
    nivel = clasificar_compromiso(duracion, clics)
    
    print(f"{id_cliente:<14} {duracion:<15} {clics:<8} {nivel}")

print("========================================================")


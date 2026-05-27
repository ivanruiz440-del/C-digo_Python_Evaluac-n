# ============================================
# Evaluación de compromiso de sesiones
# Jeimer Ivan Ruiz Rojas
# ============================================

# Lista para almacenar las sesiones
sesiones = []

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Entrada de datos
print("===== REGISTRO DE SESIONES =====")

cantidad = int(input("Ingrese la cantidad de sesiones: "))

for i in range(cantidad):

    print("\nSesión", i + 1)

    id_cliente = input("Ingrese ID del cliente: ")
    duracion = int(input("Ingrese duración en segundos: "))
    clics = int(input("Ingrese número de clics: "))

    # Guardar datos en la matriz
    sesiones.append([id_cliente, duracion, clics])


# Salida de resultados
print("\n===== INFORME DE COMPROMISO =====")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("\nCliente:", id_cliente)
    print("Duración:", duracion, "segundos")
    print("Clics:", clics)
    print("Clasificación:", clasificacion)
    print("--------------------------------")

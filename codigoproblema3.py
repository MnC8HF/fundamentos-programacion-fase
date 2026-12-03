# Fase 5 - Evaluación Final POA
# Problema 3: Inventario - artículos que necesitan reabastecimiento
# Curso: Fundamentos de Programación (213022)

# ---------------------------------------------------------
# 1. DATOS INICIALES (la matriz)
# Cada fila es un artículo con este formato:
# [Código, Nombre, Stock actual, Stock mínimo requerido]
# ---------------------------------------------------------
inventario = [
    ["A001", "Mouse", 9, 10],
    ["A002", "Teclado", 12, 8],
    ["A003", "Monitor", 1, 5],
    ["A004", "Cable HDMI", 1, 15],
    ["A005", "Memoria USB", 0, 20],
    ["A006", "Audífonos", 9, 6],
]


# ---------------------------------------------------------
# 2. MÓDULO (la función)
# Recibe el stock actual y el stock mínimo y devuelve
# cuántas unidades hay que pedir.
# ---------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# ---------------------------------------------------------
# 3. SALIDA (el informe)
# Recorremos la matriz fila por fila con un ciclo for
# ---------------------------------------------------------
print("=== INFORME DE REABASTECIMIENTO ===")
print()

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print(nombre, "-> cantidad a pedir:", cantidad_a_pedir)
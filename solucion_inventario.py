
# Programa para el control de inventario y reabastecimiento
# Problema 3 - Fase 5
# Curso: Fundamentos de Programacion

# Matriz con los datos de los articulos:
# Codigo, nombre, stock actual y stock minimo

inventario = [
    ["A001", "Cuadernos", 8, 15],
    ["A002", "Lapices", 20, 10],
    ["A003", "Borradores", 4, 12],
    ["A004", "Carpetas", 10, 10],
    ["A005", "Marcadores", 3, 8]
]

# Funcion para calcular la cantidad que se debe solicitar

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar el informe de reabastecimiento

print("======================================")
print("    INFORME DE REABASTECIMIENTO")
print("======================================")

# Recorrer todos los articulos de la matriz

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(
        stock_actual, stock_minimo
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)

    if cantidad_pedir > 0:
        print("Cantidad que debe solicitar:", cantidad_pedir)
    else:
        print("No necesita reabastecimiento")

print("--------------------------------------")
print("Fin del informe")

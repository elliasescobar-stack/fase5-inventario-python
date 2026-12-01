
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario

# Matriz de inventario
inventario = [
    ["A001", "Teclado", 5, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audífonos", 10, 10],
    ["A005", "Memoria USB", 4, 20]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Encabezado del programa
print("======================================")
print(" SISTEMA DE REABASTECIMIENTO")
print("======================================")

# Recorrer la matriz de inventario
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(f"Artículo: {nombre}")
    print(f"Cantidad a pedir: {cantidad} unidades")
    print("--------------------------------------")

print("Proceso finalizado correctamente.")

# Matriz de inventario
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 5, 10],
    ["A004", "Impresora", 12, 12],
    ["A005", "Disco Duro", 3, 8]
]
 
# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

 
# Mostrar resultados
print("ARTICULOS QUE REQUIEREN REABASTECIMIENTO")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
 
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
 
    print("Articulo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("-" * 30)

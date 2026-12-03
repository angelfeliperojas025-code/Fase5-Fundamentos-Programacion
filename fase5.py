# Fase 5 - Fundamentos de Programación
# Problema 3: Reabastecimiento de inventario

inventario = [
    ["A001", "Cuadernos", 12, 20],
    ["A002", "Lapices", 45, 30],
    ["A003", "Borradores", 4, 15],
    ["A004", "Marcadores", 10, 10],
    ["A005", "Reglas", 2, 8]
]

# Funcion que calcula cuantas unidades se deben pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Funcion que muestra el reporte de inventario
def mostrar_reabastecimiento(matriz):
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 45)
    print(f"{'Articulo':<18}{'Cantidad a pedir':>18}")
    print("-" * 45)

    for articulo in matriz:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print(f"{nombre:<18}{cantidad:>18}")

# Llamada a la funcion principal
mostrar_reabastecimiento(inventario)

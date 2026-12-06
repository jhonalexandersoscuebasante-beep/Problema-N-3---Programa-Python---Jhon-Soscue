#Jhon Alexander Soscue Basante
#Grupo 605
#Programa: Ingenieria en Sistemas
#Codigo Fuente: Autoria propia

#Problema Fase 5 : N°3

inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 4, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Disco duro", 3, 10]
]

def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


def mostrar_informe(inventario):

    print("\n==========================================")
    print("       RESULTADO DE REABASTECIMIENTO")
    print("==========================================")

    print(f"{'ARTICULO':<18} {'CANTIDAD PARA PEDIR':>18}")
    print("------------------------------------------")

    
    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

       
        cantidad_pedir = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )

        
        print(f"{nombre:<18} {cantidad_pedir:>18}")

    print("==========================================")


mostrar_informe(inventario)

# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 3: Herramienta de reabastecimiento de inventario
VERSIÓN 1 (básica): matriz fija + función + ciclo for.

Formato de cada fila de la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir para un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Matriz de inventario (6 artículos, mínimo exigido: 5)
    inventario = [
        ["A001", "Teclado",  15, 20],
        ["A002", "Mouse",    30, 25],
        ["A003", "Monitor",   4, 10],
        ["A004", "Cable HDMI", 8, 8],
        ["A005", "Impresora", 2,  5],
        ["A006", "Memoria USB", 50, 40],
    ]

    print("=" * 45)
    print("   REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 45)

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<15} -> Cantidad a pedir: {cantidad}")

    print("=" * 45)


if __name__ == "__main__":
    main()

"""
=======================================================================
Archivo: actividad_4.py
Descripción: Programa que calcula el subtotal de dos artículos y 
             luego calcula el costo total multiplicándolo por la cantidad comprada.
=======================================================================
"""

# Usamos constantes en mayúsculas para evitar usar "números mágicos" directamente en el código
CANTIDAD_COMPRADA = 3

def calcular_subtotal(precio_1, precio_2):
    """
    Calcula la suma de los precios de dos productos.
    
    Parámetros:
    precio_1 (int o float): Precio del primer producto.
    precio_2 (int o float): Precio del segundo producto.
    
    Retorna:
    int o float: El subtotal de la compra.
    """
    subtotal = precio_1 + precio_2
    return subtotal

def calcular_total(subtotal, cantidad):
    """
    Calcula el total a pagar multiplicando el subtotal por la cantidad.
    
    Parámetros:
    subtotal (int o float): El costo base calculado.
    cantidad (int): Cuántos paquetes/grupos de estos productos se llevan.
    
    Retorna:
    int o float: El precio total final.
    """
    total = subtotal * cantidad
    return total

# Asignamos nombres significativos a las variables en lugar de "x" y "y"
precio_producto_a = 5
precio_producto_b = 8

# Ejecución lógica del programa
subtotal_compra = calcular_subtotal(precio_producto_a, precio_producto_b)
total_final = calcular_total(subtotal_compra, CANTIDAD_COMPRADA)

print("El total final es:", total_final)
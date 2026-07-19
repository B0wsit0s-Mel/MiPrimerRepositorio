"""
=======================================================================
Archivo: actividad_1.py
Descripción: Programa que solicita dos números al usuario y muestra 
             el resultado de su suma y su resta.
=======================================================================
"""

def calcular_suma(numero1, numero2):
    """
    Calcula la suma matemática de dos números.

    Parámetros:
    numero1 (int): El primer número a sumar.
    numero2 (int): El segundo número a sumar.

    Retorna:
    int: El resultado de la suma de ambos parámetros.
    """
    return numero1 + numero2

def calcular_resta(numero1, numero2):
    """
    Calcula la resta matemática entre dos números.

    Parámetros:
    numero1 (int): El número base (minuendo).
    numero2 (int): El número que se va a restar (sustraendo).

    Retorna:
    int: El resultado de la resta.
    """
    return numero1 - numero2

# Solicitamos los datos al usuario y los convertimos directamente a enteros
primer_valor = int(input("Ingresa el primer número: "))
segundo_valor = int(input("Ingresa el segundo número: "))

# Calculamos e imprimimos los resultados llamando a las funciones
print("El resultado de la suma es:", calcular_suma(primer_valor, segundo_valor))
print("El resultado de la resta es:", calcular_resta(primer_valor, segundo_valor))
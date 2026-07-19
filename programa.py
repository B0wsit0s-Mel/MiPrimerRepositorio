print("=======================================")
print("   SISTEMA DE REGISTRO DE USUARIOS")
print("=======================================\n")

nombre = input("Ingresa tu nombre: ")

# Validacion para asegurarnos de que la edad sea un numero
while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        break
    except ValueError:
        print("Error: Por favor ingresa un número válido para la edad.")

print(f"\n¡Hola {nombre}! Tienes {edad} años. Registro exitoso.")
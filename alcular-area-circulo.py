import math

#Paso 1. Solicitar al usuario ingresar el radio del circulo
radio = float(input("Por favor, ingrese el radio del circulo: "))

#Paso 2. Calcular el area del circulo usando la formula area = pi * radio⌃2
area = math.pi * (radio**2)

#Paso 3. Mostrar al usuario el area calculada
print("El area del círculo con radio ", radio, " es: ", area)
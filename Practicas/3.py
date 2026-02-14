"""Verificación de año bisiesto y edad legal:
Pide el año de nacimiento y determina si es bisiesto. Luego calcula la edad del usuario
y verifica si es mayor de edad (18+)."""
año = int(input("ingrese su año de nacimiento: "))
if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
    print("El año es bisiesto.")
else:
    print("El año no es bisiesto.")

año_actual = 2026
edad = año_actual - año
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")
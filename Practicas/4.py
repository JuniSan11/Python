"""Clasificación de productos:
Pide nombre, precio y categoría (tecnología, alimentos, ropa). Dependiendo de la
categoría y precio, aplica diferentes tipos de impuestos y clasificaciones (lujo, básico,
etc.)."""
nombre = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio del producto: "))
categoria = input("Ingrese la categoría del producto (tecnologia, alimentos, ropa): ").lower()
impuesto = 0
if categoria == "tecnologia":
    impuesto = precio * 0.15
    if precio > 1000:
        clasificacion = "lujo"
    else:
        clasificacion = "básico"
elif categoria == "alimentos":
    impuesto = precio * 0.05
    if precio > 100:
        clasificacion = "lujo"
    else:
        clasificacion = "básico"
elif categoria == "ropa":
    impuesto = precio * 0.10
    if precio > 500:
        clasificacion = "lujo"
    else:
        clasificacion = "básico"
print("producto:", nombre)
print("categoria:", categoria)
print("precio:", precio)
print("impuesto:", impuesto)
print("clasificación:", clasificacion)
print("El precio a pagar es: ", precio + impuesto)
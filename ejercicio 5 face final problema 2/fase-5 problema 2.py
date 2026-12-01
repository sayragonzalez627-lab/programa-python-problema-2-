
# Programa: Promociones del menú de un restaurante

# Matriz de productos
menu = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 35000],
    ["Perro caliente", "Comidas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Jugo natural", "Bebidas", 12000],
    ["Ensalada", "Saludable", 20000]
]

# Datos de la promoción
CATEGORIA_OBJETIVO = "Comidas"
UMBRAL = 20000
DESCUENTO = 0.15


# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("PROMOCIONES DEL RESTAURANTE")
print("----------------------------------------------")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", f"{precio_final:,.0f}".replace(",", "."))
    print("----------------------------------------------")

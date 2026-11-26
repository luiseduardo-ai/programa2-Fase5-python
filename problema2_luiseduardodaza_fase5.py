# Nombre: Luis Eduardo Daza Hernández
# Grupo: 1003
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código Fuente: Autoría Propia

menu =[
   ["Hamburguesa", "Comidas Rapidas", 25000],
   ["Pizza", "Comidas Rapidas", 35000],
   ["Ensalada", "Saludable", 18000],
   ["Limonada", "Bebidas", 8000],
   ["Pasta", "Platos fuertes", 30000],
   ["Gaseosa", "Bebidas", 6000]
]

categoria_objetivo = "Comidas Rapidas"
umbral = 20000

def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral:
        valor_descuento = precio * 0.15
        precio_final = precio - valor_descuento
        return precio_final
    else: 
        return precio

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    precio_final = calcular_precio_final(categoria, precio)
    print(f"Producto Seleccionado: {nombre} |Categoria: {categoria} |Precio Base del Producto: ${precio} |Precio Final: ${precio_final:.0f}")

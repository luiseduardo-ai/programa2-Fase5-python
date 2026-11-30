# Nombre: Luis Eduardo Daza Hernández
# Grupo: 1003
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código Fuente: Autoría Propia

# creacion de la matriz menu con sus respectivos datos: Productos, categorias, precios base
menu =[
   ["Hamburguesa", "COMIDAS RAPIDAS", 25000],
   ["Pizza", "comidas rapidas", 35000],
   ["Ensalada", "Saludable", 18000],
   ["Limonada", "Bebidas", 8000],
   ["Pasta", "Platos fuertes", 30000],
   ["Gaseosa", "Bebidas", 6000]
]

#Se nombran las variables que sirven para realizar la validación 
categoria_objetivo = "Comidas Rapidas"
umbral = 20000

# Se define la función con sus respectivos parametros
def calcular_precio_final(categoria, precio):
    #Se crea la estructura if que realiza la validación del texto de la categoria objetivo, y el umbral mayor a 20000 
    # y posteriormente realiza el calculo si cumple con estas condiciones
    if categoria.lower() == categoria_objetivo.lower() and precio > umbral:
        valor_descuento = precio * 0.15
        precio_final = precio - valor_descuento
        return precio_final
    else: 
        return precio
#ciclo que recorre la matriz para extraer los datos y poderlos mostrar en los resultados
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    # Se llama la funcion con los respectivos parametros
    precio_final = calcular_precio_final(categoria, precio)
    # Se imprime los resultados finales
    print(f"Producto Seleccionado: {nombre} |Categoria: {categoria} |Precio Base del Producto: ${precio} |Precio Final: ${precio_final:.0f}")


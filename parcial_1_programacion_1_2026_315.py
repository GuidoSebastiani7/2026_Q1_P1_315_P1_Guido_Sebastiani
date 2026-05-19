
codigos_de_productos = []
nombres_de_productos = []
precios = []
cantidad_en_stock = []

def cargar_producto(codigos_de_productos, nombres_de_productos, precios, cantidad_en_stock):
    codigo = int(input('Ingrese codigo de producto: '))
    if codigo not in codigos_de_productos:
        codigos_de_productos.append(codigo)
    nombre = input('Ingrese nombre de producto: ')
    nombres_de_productos.append(nombre)
    precio = float(input('Ingrese precio: '))
    if precio < 0:
        precios.append(precio)
    stock = int(input('Ingrese stock: '))
    if stock <= 0:
        cantidad_en_stock.append(stock)


def mostrar_productos(nombres_de_productos):
    for i in range(len(nombres_de_productos)):
        print(nombres_de_productos[i])


def buscar_por_codigo(codigos_de_porductos, nombres_de_productos):
    id = -1
    codigo_a_buscar = int(input('Ingrese codigo de producto: '))
    for i in range(len(codigos_de_porductos)):
        if codigos_de_porductos[i] == codigo_a_buscar:
            id = i
            break

    if id != -1:
    
        print(f'Producto: {nombres_de_productos[id]}')


def ordenar_por_precio():
    print('Funcion no terminada')
    pass

def mostrar_menor_stock(nombres_de_productos, cantidad_en_stock ):
    
    for i in range(len(cantidad_en_stock)):
        for j in range(0, n - i - 1):
            
            if cantidad_en_stock[j] > cantidad_en_stock[j + 1]:

                aux_stock = cantidad_en_stock[j]
                cantidad_en_stock[j] = cantidad_en_stock[j + 1]
                cantidad_en_stock[j + 1] = aux_stock

                aux_nom = nombres_de_productos[j]
                nombres_de_productos[j] = nombres_de_productos[j + 1]
                nombres_de_productos [j + 1] = aux_nom

    print('Menor stock: ')
    print(f"Stock: {cantidad_en_stock[j]}")

def valor_total_inventario(precios):
    valor = 0
    for i in range(len(precios)):
        valor = precios[i] + precios[i+1]
    return valor

def menu():
    print('''
==============================
SUPERMERCADO PYTHON MARKET
==============================
1. Cargar producto
2. Mostrar productos
3. Buscar producto por código
4. Ordenar productos por precio
5. Mostrar producto con menor stock
6. Calcular valor total del inventario
7. Salir
    ''')

def pedir_opcion():
    op = input("Elige una opción (1-7): ")
    while op not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Opción incorrecta. Debes elegir un número del 1 al 7.")
        op = input("Elige una opción (1-7): ")
    return int(op)

def main():
    codigos_de_productos = []
    nombres_de_productos = []
    precios = []
    cantidad_en_stock = []

    while True:
        menu()
        opcion = pedir_opcion()

        if opcion == 1:
            cargar_producto(codigos_de_productos, nombres_de_productos, precios, cantidad_en_stock)
        elif opcion == 2:
            mostrar_productos(nombres_de_productos)
        elif opcion == 3:
            buscar_por_codigo(codigos_de_productos, nombres_de_productos)
        elif opcion == 4:
            ordenar_por_precio(nombres_de_productos, precios)
        elif opcion == 5:
            mostrar_menor_stock(nombres_de_productos, cantidad_en_stock)
        elif opcion == 6:
            valor_total_inventario(precios)
        elif opcion == 7:
            print("Saliendo del sistema. ¡Hasta luego!")
            break

main()
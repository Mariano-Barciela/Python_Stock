

import sqlite3
con = sqlite3.connect("inventario.db")

cur = con.cursor()

# productos = [
#                 ("Peine" , "Higiene", 50 ,1200),    
#                 ("Crema" , "Estética", 20 ,7000),
#                 ("Jabon de Tocador" , "Higiene", 15 , 2000)
#             ]


def mostrar_producto(prod):
    print("Número de producto:", prod[0])
    print("Nombre del producto:", prod[1])
    print("Categoria:", prod[2])
    print("Cantidad: ", prod[3])
    print("Precio:", prod[4])
    print("")   


def agregar_producto():
    print("\nAlta de Producto\n")
        
    # Agregar un producto
    nombre = input("Ingrese el nombre del producto: ").strip()        
    categoria = input("Ingrese la categoría del producto: ").strip()
    
    cantidad = input("Ingrese la cantidad del producto: ").strip() 
    precio = input("Ingrese el precio del producto: ").strip() 
    
    if nombre == "" or categoria == "" or precio == "" or cantidad == "":
        print("Ningún campo puede estar vacío")
    else:
        try:
            cantidad = int(cantidad)
            precio = int(precio)
            
            # productos.append([nombre, categoria, cantidad, precio])
            
            cur.execute("""
                            INSERT INTO productos (nombre, categoria, cantidad, precio)
                            VALUES (?, ?, ?, ?)
                           """, (nombre, categoria, cantidad, precio))    
                        
            # cur.execute(f'INSERT INTO productos (nombre, categoria, cantidad, precio) values("{nombre}", "{categoria}" , {cantidad}, {precio});')            
                        
            con.commit()
            
            print("Alta realizada exitosamente")
        except ValueError:
            print("La cantidad y/o precio deben ser valores numéricos")
        
def listar_productos():        
    print("\nListado de productos\n")  
    
    res = cur.execute("select * from productos")
    productos = res.fetchall()
    
    for i in range(0,len(productos),1):
        print("Número de producto:", productos[i][0])
        print("Nombre del producto:", productos[i][1])
        print("Categoria:", productos[i][2])
        print("Cantidad: ", productos[i][3])
        print("Precio:", productos[i][4])
        print("")        


def actualizar_stock():
    print("\nActualización de Stock\n") 
    
    listar_productos()
    
    id = int(input("Ingrese el número de producto cuyo stock desea actualizar: "))
    
    nueva_cantidad = int(input("Ingrese la nueva cantidad de stock: "))
    
    cur.execute(f"UPDATE productos SET cantidad = {nueva_cantidad} WHERE id = {id}")
    con.commit()
    
    print("Modificación realizada con éxito")
    


def buscar_producto():
    print("\nBúsqueda de un Producto\n")
    
    producto_buscado = input("Ingrese el nombre del producto que desea consultar: ").strip().lower()
    
    res = cur.execute(f"select * from productos where lower(nombre) = '{producto_buscado}'")
    producto = res.fetchone()  
    
    if producto is None:
        print("\nNo se encontró un producto bajo ese nombre\n")
    else: 
        print("Identificador del producto: ", producto[0])      
        print("Nombre del producto:", producto[1])
        print("Categoria:", producto[2])
        print("Cantidad stock:", producto[3])
        print("Precio:", producto[4])      
          
            
    # for producto in productos:    
    #     if producto_buscado.lower() in producto[0].lower():
    #         print("Nombre del producto:", producto[0])
    #         print("Categoria:", producto[1])
    #         print("Cantidad stock:", producto[2])
    #         print("Precio:", producto[3])
            
    #         break 
    # else:
    #     print("\nEl producto buscado no está en la lista\n")
    

def eliminar_producto():
    print("\nBaja de Producto\n") 
    
    listar_productos()

    id = int(input("Ingrese el número de producto que desea eliminar: "))

    cur.execute(f"delete from productos where id = {id}")
    
    con.commit()
    
    print("Se ha dado de baja un producto")


def reporte_bajo_stock():
    print("\nReporte Bajo Stock\n")    
    
    minimo_stock = int(input("Ingrese la cantidad de stock mínimo esperada: "))
    
    # hay_minimo = False
    
    res = cur.execute("SELECT * FROM productos WHERE cantidad <= ?", (minimo_stock,) )
    productos = res.fetchall()
    
    if not productos:
        print("No se encontraron productos cuya cantidad sea igual o inferior al mínimo")
    else:
        for i in range(0,len(productos),1):
            print("Número de producto:", productos[i][0])
            print("Nombre del producto:", productos[i][1])
            print("Categoria:", productos[i][2])
            print("Cantidad: ", productos[i][3])
            print("Precio:", productos[i][4])
            print("")        
    

def menu_principal():
    print("\nSistema de Gestión Básica De Productos\n")

    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Actualizar stock")
    print("4. Buscar producto")
    print("5. Eliminar producto")
    print("6. Reporte de bajo stock")
    print("7. Salir\n")



### Programa Principal ###

menu_principal()
opcion = int(input("Ingrese la opción deseada: "))

while opcion != 7:
    if opcion == 1:
        agregar_producto()
    elif opcion == 2:
        listar_productos()
    elif opcion == 3:    
        actualizar_stock()
    elif opcion == 4:
        buscar_producto()
    elif opcion == 5:
        eliminar_producto()
    elif opcion == 6:
        reporte_bajo_stock()
    else: 
        print("Ingresó una opción incorrecta")          
        
    menu_principal()

    opcion = int(input("Ingrese la opción deseada: "))

print("Gracias por usar la aplicación")
con.close()
    
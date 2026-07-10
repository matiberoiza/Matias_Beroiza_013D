import time
def menu():
    print("""
========== MENU PRINCIPAL ==========
1. Asientos por ciudad de origen
2. Busqueda de recorridos por rango de precio
3. Actualizar precio de recorrido
4. Agregar recorrido
5. Eliminar recorrido
6. Salir""")
def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar valores enteros")
def leer_opcion():
    while True:
        opcion = pedir_entero("Ingrese la opcion (1-6)\nr: ")
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Ingrese solo numeros dentro del rango (1-6)")
def main():
                    #Codigo: [Origen, destino, distancia_km, tipo_bus, servicio, tiene_wifi]
    recorridos = {  'R001': ['Santiago', 'Valparaiso',120, 'normal',    'dia',   True ],
                    'R002': ['Santiago', 'Concepcion',500, 'cama',      'noche', True ],
                    'R003': ['La serena','Coquimbo',   15, 'normal',    'dia',   False ],
                    'R004': ['Temuco',   'Valdivia',  165, 'semi-cama', 'dia',   True ],
                    'R005': ['Iquique',  'Arica',     310, 'cama',      'noche', False ],
                    'R006': ['Santiago', 'Rancagua',   90, 'normal',    'dia',   True ]
                    }


                #codigo: [precio, asientos]
    venta = {   'R001': [7990, 20 ],
                'R002': [25990, 0],
                'R003': [1990, 35],
                'R004': [12990, 8],
                'R005': [18990, 3],
                'R006': [4990, 12]
                }
    while True:
        menu()
        opcion = leer_opcion()
        match opcion:
            case 1:
                buscar_asientos_por_origen(recorridos,venta)
            case 2:
                buscar_pmin_pmax(recorridos,venta)
            case 3:
                minimain_actualizar_precio(recorridos,venta)
            case 4:
                pass
            case 5:
                pass
            case 6:
                for x in range(0,2):
                    for i in range(0,4):
                        print(f"\rSaliendo{'.' * i}", end="")
                        time.sleep(0.5)
                print("\nPrograma Finalizado.")
                break
def validar_num_positivo(numero):
    return numero > 0

def pedir_origen():
    return input("Ingrese el origen a buscar: ").strip().lower()

def buscar_asientos_por_origen(recorridos,venta):
    total_asientos = 0
    origen_encontrado = False
    while True:
        origen_a_buscar = pedir_origen()
        if not origen_a_buscar:
            print("Porfavor ingrese algo")
            continue
        for codigo, datos in recorridos.items():
            if datos[0].lower() == origen_a_buscar.lower():
                origen_encontrado = True
                if codigo in venta:
                    total_asientos += venta[codigo][1]
        if not origen_encontrado:
            print("El origen que ingreso no existe en el registro ")
            continue
        else:
            asientos_origen(origen_a_buscar)
            print(f"Tiene un total de {total_asientos} asientos. ")
            return

def asientos_origen(origen):
    print(f"El origen {origen} fue encontrado con exito")

def ingresar_pmin_pmax():
    while True:
        p_min = pedir_entero("Ingrese el precio minimo: ")
        if not validar_num_positivo(p_min):
            print("El precio minimo debe ser mayor que 0")
            continue
        p_max = pedir_entero("Ingrese el precio maximo: ")
        if not validar_num_positivo(p_max):
            print("El precio maximo debe ser mayor que 0")
            continue
        if p_min > p_max:
            print("El precio minimo no puede ser mayor que el precio maximo")
            continue
        return p_min,p_max
    
def buscar_pmin_pmax(recorrido,venta):
    p_min,p_max = ingresar_pmin_pmax()
    rango_precios = []
    for clave, valor in venta.items():
        if p_min <= valor[0] and p_max >= valor[0]:
            origen = recorrido[clave][0]
            destino = recorrido[clave][1]
            codigo = clave
            rango_precios.append(f"{origen}-{destino}-{codigo}")
    rango_precios.sort()
    if rango_precios is None:
        print("No hay recorridos en ese rango de precio")
    else:
        print(rango_precios)


def mostrar_codigos_y_precio(venta):
    return "Codigos:\n" + "\n".join(f"codigo{i + 1}: {codigo} - Precio: ${valor[0]}" for i,(codigo,valor) in enumerate(venta.items(),0))
                                    
def buscar_codigo(venta,codigo):
    return codigo in venta

def pedir_codigo():
    return input("ingrese el codigo: ").strip().upper()

def pedir_precio():
    return pedir_entero("Ingrese el nuevo precio: $")

def confirmado(mensaje):
    while True:
        resp = input(mensaje).strip().lower()
        if resp == "s":
            return True
        elif resp == "n":
            return False
        else:
            print("Ingrese s para si y n para no")
def minimain_actualizar_precio(recorrido,venta):
    while True:
        print(mostrar_codigos_y_precio(venta))
        codigo = pedir_codigo()
        encontrado = buscar_codigo(venta,codigo)
        if not encontrado:
            print("Codigo no existe en el registro")
            continue
        else:
            nuevo_valor = pedir_precio()
            venta[codigo][0] = nuevo_valor
            print("Precio actualizado")
            confirmacion = confirmado("Desea actualizar otro precio? (s/n)\nr: ")
            if confirmacion:
                continue
            else:
                return

def pedir_nuevo_origen():
    return input("Ingrese origen: ").strip().title()

def pedir_nuevo_destino():
    return input("Ingrese el destino: ").strip().title()

def pedir_nueva_distancia():
    return pedir_entero("Ingrese la nueva distancia: ")

def pedir_nuevo_tipo_bus():
    return input("Ingrese el tipo de bus: ")

def pedir_nuevo_servicio():
    return input("Ingrese el servicio: ").strip().lower()

def pedir_nuevo_wifi():
    respuesta = confirmado("El recorrido va con wifi? (s/n)\nr: ")
    if confirmado:
        return True
    else:
        return False
    
def pedir_asientos_nuevos():
    return pedir_entero("Ingrese la cantidad de asientos: ")

def agregar_recorrido(recorridos,venta,codigo,origen,destino,distancia,tipo_bus,servicio,tiene_wifi,precio,asientos):
    while True:
        ncodigo = pedir_codigo(codigo)
        if ncodigo in recorridos:
            print("El codigo ya existe porfavor ingrese otro")
            continue
        norigen = pedir_origen(origen)
        ndestino = pedir_nuevo_destino(destino)
        ndistancia = pedir_nueva_distancia(distancia)
        ntipo_bus = pedir_nuevo_tipo_bus(tipo_bus)
        nservicio = pedir_nuevo_servicio(servicio)
        ntienewifi = pedir_nuevo_wifi(tiene_wifi)
        nprecio = pedir_precio(precio)
        nasientos = pedir_asientos_nuevos(asientos)

        recorridos[ncodigo] = [norigen,ndestino,ndistancia,ntipo_bus,nservicio,ntienewifi]
        venta[ncodigo] = [nprecio,nasientos]

def agregar(recorrido,venta):
    pass
main()


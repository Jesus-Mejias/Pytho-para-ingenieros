import csv  

def lista_csv():
    datos = [
        ["ID","Producto", "Unidades", "Material", "Costo_unitario"],
        ("1001","Collar", 15, "Oro", 900),
        ("1002", "Pulso", 17, "Plata", 120),
        ("1003", "Aretes", 22, "Plata", 100),
        ("1004", "Anillos", 50, "Acero", 50),
        ("1005", "Esclavas", 18, "Oro", 30),
    ]

    with open('produccion.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(datos)

def leer_datos(archivo):
    registros = []
    with open(archivo, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for fila in reader:
            registro = (
                fila['ID'],
                fila['Producto'],
                int(fila['Unidades']),
                fila['Material'],
                float(fila['Costo_unitario'])
            )
            registros.append(registro)
    return registros

def analizar_produccion(registros):
    produccion_por_producto = {}
    materiales_unicos = set()
    costo_total = 0.0
   
    for reg in registros:
        id_prod, nombre, unidades, material, costo = reg
   
        produccion_por_producto[nombre] = produccion_por_producto.get(nombre, 0) + unidades
        materiales_unicos.add(material)
        costo_total += unidades * costo

    return produccion_por_producto, materiales_unicos, costo_total

def escribir_informe(nombre_salida, stats):
    prod_dict, materiales_set, costo_total = stats

    with open(nombre_salida, 'w', encoding='utf-8') as f:
        f.write("--- INFORME DE PRODUCCIÓN ---\n")
        f.write(f"Costo Total de Producción: ${costo_total:.2f}\n\n")
        f.write("Unidades por Producto:\n")
        for prod, cant in prod_dict.items():
            f.write(f"- {prod}: {cant} unidades\n")
       
        f.write("\nMateriales Utilizados:\n")
        f.write(", ".join(materiales_set))

# Flujo principal
lista_csv()
datos_produccion = leer_datos('produccion.csv')

if datos_produccion:
    resultados = analizar_produccion(datos_produccion)
    escribir_informe('informe_final.txt', resultados)

print("Proceso completado. Revisa 'informe_final.txt'.")

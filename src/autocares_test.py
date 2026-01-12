from autocares import *

datos = lee_autocares("./data/autocares.csv")

print(f"Numero de registros leidos: {len(datos)}")

print("Los 4 primeros registros son:")
for dato in datos[:4]:
    print(dato)
    
print("Los 4 ultimos registros son:")
for dato in datos[-4:]:
    print(dato)
    
print("---------------------------------")
print(viaje_mas_kilometros(datos))

print("---------------------------------")
print(autocar_mayor_beneficio(datos))

print("---------------------------------")
print(promedio_viajeros_por_tipo(datos))

print("---------------------------------")
print(meses_mas_viajeros_por_tipo(datos, 3))
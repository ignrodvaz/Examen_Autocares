from collections import defaultdict
import csv
from typing import NamedTuple 
from datetime import date, datetime 
Viaje = NamedTuple("Viaje",      
       [("inicio", datetime),   #fecha y hora de inicio del viaje. 
        ("fin", datetime),      #fecha y hora de fin del viaje. 
        ("kms", float),         #kilometros recorridos. 
        ("num_viajeros", int)]) #número de viajeros. 
 
Autocar = NamedTuple("Autocar",      
      [("matricula", str),        #matrícula del autocar.  
       ("marca", str),            #marca del autocar. 
       ("plazas", int),           #número de plazas para viajeros. 
       ("tipo", str),             #tipo del autocar. 
       ("precio",int),            #precio que cuesta alquilarlo diariamente. 
       ("viajes", list[Viaje])])  #Lista con los viajes realizados.

def lee_autocares(ruta:str)->list[Autocar]:
    with open(ruta, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=",")
        next(lector)
        lista_autocares = []
        for (matricula, marca, plazas, tipo, precio, viajes) in lector:
            plazas = int(plazas)
            precio = int(precio)
            viajes = parsea_viajes(viajes)
            autocares = Autocar(matricula, marca, plazas, tipo, precio, viajes)
            lista_autocares.append(autocares)
    return lista_autocares

def parsea_viajes(viajes):
    if not viajes or viajes.strip() == "":
        return []
    
    viajes = viajes.strip("[]")
    
    lista_viajes = []
    
    trozos_viajes = viajes.strip().split("*")
    
    for trozo in trozos_viajes:
        datos = trozo.strip().split(";")
        
        if len(datos) == 4:
            inicio, fin, kms, num_viajeros = datos
            
            inicio = datetime.strptime(inicio, "%d/%m/%Y %H:%M")
            fin = datetime.strptime(fin, "%d/%m/%Y %H:%M")
            kms = float(kms)
            num_viajeros = int(num_viajeros)
            
            viaje_obj = Viaje(inicio, fin, kms, num_viajeros)
            
            lista_viajes.append(viaje_obj)
            
    return lista_viajes

def viaje_mas_kilometros(autocares:list[Autocar], marcas:set[str]|None=None)-> tuple[str, Viaje]: 
    mejor_viaje = None
    mejor_matricula = None
    max_kms = 0
    for autocar in autocares:
        if marcas is None or autocar.marca in marcas:
            for viaje in autocar.viajes:
                if viaje.kms > max_kms:
                    mejor_viaje = viaje
                    mejor_matricula = autocar.matricula
                    max_kms = viaje.kms
    return (mejor_matricula, mejor_viaje)

def autocar_mayor_beneficio(autocares: list[Autocar]) -> tuple[str, str, float]:
    mejor_beneficio = 0
    mejor_matricula = None
    mejor_marca = None
    
    for autocar in autocares:
        # Acumulador para la suma de beneficios de ESTE autocar
        beneficio_total_autocar = 0
        
        for viaje in autocar.viajes:
            # 1. TRUCO DE FECHAS: Usar .date() para ignorar las horas y contar días naturales
            dias_viaje = (viaje.fin.date() - viaje.inicio.date()).days + 1
            
            # 2. LÓGICA DEL EXAMEN: Calcular beneficio POR VIAJE y sumar
            if viaje.kms > 0:
                beneficio_viaje = (autocar.precio * dias_viaje) / viaje.kms
                beneficio_total_autocar += beneficio_viaje
        
        # Comparamos el total acumulado de este autocar con el campeón
        if beneficio_total_autocar > mejor_beneficio:
            mejor_beneficio = beneficio_total_autocar
            mejor_matricula = autocar.matricula
            mejor_marca = autocar.marca
            
    return (mejor_matricula, mejor_marca, mejor_beneficio)

def promedio_viajeros_por_tipo(autocares: list[Autocar], fecha:date|None=None) ->dict[str,float|None]:
    dicc = defaultdict(int)
    contador_viajes = defaultdict(int)
    for autocar in autocares:
        for viaje in autocar.viajes:
            if fecha is None or (fecha > viaje.inicio.date() and fecha < viaje.fin.date()):
                dicc[autocar.tipo] += viaje.num_viajeros
                contador_viajes[autocar.tipo] += 1
    
    resultado = {}
    
    for tipo, num_viajeros in dicc.items():
        resultado[tipo] = (num_viajeros / contador_viajes[tipo])
    return resultado

def meses_mas_viajeros_por_tipo(autocares:list[Autocar],n:int)->dict[str,list[tuple[int,int]]]:
    dicc = defaultdict(lambda: defaultdict(int))
    for autocar in autocares:
        for viaje in autocar.viajes:
            dicc[autocar.tipo][viaje.inicio.month] += viaje.num_viajeros
    
    resultado = {}
    for tipo, mes in dicc.items():
        lista = list(mes.items())
        lista_ordenada = sorted(lista, key=lambda x:x[1], reverse=True)
        resultado[tipo] = lista_ordenada[:n]
    return resultado
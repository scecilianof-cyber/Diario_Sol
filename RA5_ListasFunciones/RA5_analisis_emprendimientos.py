"""Practica Semana 07: analisis de emprendimientos costarricenses.

Complete los espacios marcados con TODO. El objetivo es generar un reporte por
sede usando listas, diccionarios, funciones, ciclos y condicionales.
"""

from sedes import sedes
def calcular_total(ventas):
    """Recibe una lista y retorna el total de ventas."""
    return sum(ventas)
def calcular_porcentaje_logro (total, meta):
    """calcular el procentaje de cumplimiento de una meta."""
    porcentaje = total / meta * 100
    return porcentaje
def calcular_clasificacion (porcentaje):
    if porcentaje >= 100:
        mensaje = "meta alcanzad, felicitaciones!"
    elif porcentaje >= 90:
        mensaje = "Advertencia, meta no lograda"
    else:
        mensaje = "Urgente: meta no alcanzada; revisar perdidas"
    return mensaje

def imprimir_reporte(datos_reporte):
    """imprime el reporte final de ventas por emprendimiento"""
    print ("\nREPORTE FINAL")
    print ("-" * 60)
    
    for fila in datos_reporte:
        print(f"sede: {fila["nombre"]}")
        print(f"provincia: {fila["provincia"]}")
        print(f"tipo: {fila["tipo"]}")
        
        print(f"total ventas semanales: ₡{fila["total"]:,.2f}")
        print (f"Porcentaje de logro: {porcentaje_emprendimiento:,.2f}")
        print (f"Clasificación del proyecto: {clasificacion}")
        
        porcentaje_diario = sum(ventas) / 5
        print (f"Promedio diario: ₡{porcentaje_diario}")
        
        print ("-" * 60)
        """Practica Semana 07: analisis de emprendimientos costarricenses.

Complete los espacios marcados con TODO. El objetivo es generar un reporte por
sede usando listas, diccionarios, funciones, ciclos y condicionales.
"""

from sedes import sedes

def calcular_total(ventas):
    """Recibe una lista y retorna el total de ventas."""
    return sum(ventas)

def calcular_porcentaje_logro (total, meta):
    """Calcula el porcentaje de cumplimiento de una meta"""
    porcentaje = total / meta * 100
    return porcentaje


def imprimir_reporte(datos_reporte):
    """Imprime el reporte final de ventas por emprendimiento"""
    
    #Encabezado
    print ("\nREPORTE FINAL")
    print ("-" * 60)
    
    for fila in datos_reporte:
        print (f"Sede: {fila ['nombre']}")
        print (f"Provincia: {fila ['provincia']}")
        print (f"Tipo: {fila ['tipo']}")
        
        print (f"Total ventas semanal: ₡{fila ['total']:,.2f}")
        print (f"Cumplimiento de meta: {fila["porcentaje"]:,.2f}%")
        
        porcentaje_diario = sum(ventas) / 5
        print (f"Promedio diario: ₡{porcentaje_diario}")
        print (fila ["clasificacion"])
#print ("la variable sedes es tipo: ", type(sedes).__name__)
#rimer_emprendimiento = sedes[0]
#rint ("primer emprendimiento:", primer_emprendimiento)
#int("el tipo de primer emprendimiento es: ", type(primer_emprendimiento).__name__)
#print("provincia: ", primer_emprendimiento["provincia"])
#rint("ventas: ", primer_emprendimiento["ventas"])
reporte = []
for emprendimiento in sedes:
    ventas = emprendimiento["ventas"]
    meta = emprendimiento ["meta"]
    nombre = emprendimiento ["nombre"]
    total_ventas = calcular_total(ventas)
    porcentaje_emprendimiento = calcular_porcentaje_logro (total_ventas, meta)
    clasificacion = calcular_clasificacion(porcentaje_emprendimiento)
    print (f"\n--- emprendimiento {nombre} ---")
    print ("total de ventas: ", total_ventas)
    print ("porcentaje de logro: ", porcentaje_emprendimiento)
    print (calcular_clasificacion(porcentaje_emprendimiento))

    reporte.append(
        {
            "nombre": emprendimiento ["nombre"],
            "provincia": emprendimiento ["provincia"],
            "tipo": emprendimiento ["tipo"],
            "total": total_ventas,
            "porcentaje": porcentaje_emprendimiento,
            "clasificacion": clasificacion
        }
    )
    #print (f"\n--- Emprendimiento {nombre} ---")
    #print ("total de ventas: ", total_ventas)
    #print ("porcentaje de logro", porcentaje_emprendimiento)
    #print (calcular_clasificacion (porcentaje_emprendimiento))
    
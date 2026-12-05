
def estadisticas():
    
    
    paradas_str = input("Cuantas paradas te has hecho hoy? ")
    while not paradas_str.isdigit():
        print("Pon un numero entero para que cuente como válido")
        paradas_str = input("Cuantas paradas te has hecho hoy? ")
    
    numero_de_paradas = 0
    paradas_nuevas = int(paradas_str)
    paradas_totales = numero_de_paradas + paradas_nuevas
    
    partidos_totales = 0
    partido = input("Hoy has jugado un partido? (Si/No) ").strip().capitalize()

    while partido not in ["Si","No"]:
        print("Respuesta incorrecta")
        partido = input("Hoy has jugado un partido? (Si/No) ").strip().capitalize()

    if partido == "Si": 
        partidos_totales += 1
        print("Perfecto!")
    elif partido == "No":
        print("Okk, suerte en el próximo partido")  

    respuesta_str = input("Como puntuas tu partido del 1 al 10? ")
    
    while True:
    
        if not respuesta_str.isdigit():
            print("Pon un número")
            respuesta_str = input("Como puntuas tu partido del 1 al 10? ")
            continue

        resp = int(respuesta_str)
        while resp not in range (1, 11):
            print("Pon un numero del 1 al 10 para almacenarlo") 
            respuesta_str = input("Como puntuas tu partido del 1 al 10? ")
            while not respuesta_str.isdigit():
                print("Pon un número")
                respuesta_str = input("Como puntuas tu partido del 1 al 10? ")
            resp = int(respuesta_str)
        else:
            nota_partido = int(resp)
            print("Perfecto, me la guardo") 
            
            break
        
    cosas_mejorar = input("En que crees que podrias haber mejorado? ")
    
    return paradas_totales, partidos_totales, nota_partido, cosas_mejorar
    
def guardar_datos(paradas_totales, partidos_totales, nota_partido, cosas_mejorar, historial_temporada):

    datos_temporada = {
    "partidos": partidos_totales,
    "paradas": paradas_totales,
    "nota": nota_partido,
    "mejorar": cosas_mejorar
                }
    
    historial_temporada.append(datos_temporada)
    print("¡Estadisticas guardadas!")
    return historial_temporada
        
def recuento_estadisticas(historial_temporada):
    
    for registro in historial_temporada:
        print(registro)
   





    


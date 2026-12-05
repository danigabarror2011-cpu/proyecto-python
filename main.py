import time
import funciones
import videojuego
historial_temporada = []


def saludar(name):
    print("--Bienvenido a mi Programa--")
    #time.sleep(1)
    print(f"Hola {name}, bienvenido, tenemos estas opciones en el sistema")

#time.sleep(2)

def mostrar_menu():
    print("-----MENU-----")
    print("Estadisticas")
    time.sleep(0.5)
    print("Calculadora")
    time.sleep(0.5)
    print("Videojuego")
    time.sleep(0.5)
    print("Salir")
    
def acceder_opciones():
    global historial_temporada
    while True:
        respuesta = input("A que opción quieres acceder? ").strip().capitalize()
   
        if respuesta == "Estadisticas":                                #Estadisticas
            print("Entrando a Estadisticas...")
         
            pregunta = input("Quieres añadir o ver tus estadisticas? (Añadir/Ver) ").strip().capitalize()
            while pregunta not in ["Añadir", "Ver"]:
                print("Porfavor, introduzca -Añadir- o -Ver")
                pregunta = input("Quieres añadir o ver tus estadisticas? (Añadir/Ver) ").strip().capitalize()
                
            if pregunta == "Añadir":
                paradas_totales, partidos_totales, nota_partido, cosas_mejorar = funciones.estadisticas()   
                historial_temporada = funciones.guardar_datos(paradas_totales, partidos_totales, nota_partido, cosas_mejorar, historial_temporada)   
                    
                coco = input("Quieres ver tus estadisticas (E) o volver al menu (M)? ").strip().capitalize()
                while coco not in ["E", "M"]:
                    print("Escribe E o M")
                    coco = input("Quieres ver tus estadisticas (E) o volver al menu (M)? ").strip().capitalize()
                        
                if coco == "E":
                    funciones.recuento_estadisticas(historial_temporada)
                    volver_menu()
                        
                elif coco == "M":
                    volver_menu()
    
                        
            elif pregunta == "Ver":
                funciones.recuento_estadisticas(historial_temporada)
                volver_menu() 

            
            
        elif respuesta == "Calculadora":                                #Calculadora
            print("Entrando a Calculadora...")
            volver_menu()
            
        elif respuesta == "Videojuego":                                 #Videojuego
            print("Entrando a Videojuego...")
            videojuego.videojuego()
            volver_menu()
        
    
        elif respuesta == "Salir":                                      #Salir
            print("Hasta luego!")
            break
    
    
        else:
            print("Porfavor, introduzca una de las opciones mencionadas")

def volver_menu():    
    
    time.sleep(1) 
    volv_menu = input("Para volver al menu, introduzca -M- : ").strip().capitalize()
    while volv_menu not in ["M", "-M-"]:
        print("Simbolo no válido")
        volv_menu = input("Para volver al menu, introduzca -M- : ").strip().capitalize()
        
    mostrar_menu()
        


saludar("Dani")
time.sleep(1)
mostrar_menu()
time.sleep(0.5)
acceder_opciones()
def videojuego():
    
    print("Bienvenido a adivina el numero!")
    import random
    numero_aleatorio = random.randint(1, 100)
    Respuesta = int(input("Adivina el numero del 1 al 100: "))
    while Respuesta != numero_aleatorio:
        if Respuesta < numero_aleatorio:
            print("El numero es mayor")
            Respuesta = int(input("Intentalo de nuevo: "))
        elif Respuesta > numero_aleatorio:
            print("El numero es menor")
            Respuesta = int(input("Intentalo de nuevo: "))
            
    print("Felicidades, lo has adivinado!")
    


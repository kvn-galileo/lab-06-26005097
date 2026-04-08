# Ejercicio #1: (Nombre del archivo: ejercicio1.py)
# Complete el programa definido en el archivo ejercicio1.py con la siguiente subrutina:
# Una funcion llamada siguienteColor que reciba de parametro un String que representa 
# un color en el semaforo y devuelva el siguiente color. Los colores (tanto el argumento como lo que devuelve)
# son Strings en ingles : "RED", "YELLOW" y "GREEN", que representan el rojo, amarillo y verde respectivamente.
# Si el color recibido es rojo, su funcion debe devolver verde, si es verde, debe devolver amarillo,
# y si es amarillo devolver rojo, si no es ninguno de esos tres colores, su funcion debe devolver "GRAY".
# El programa provee una simulacion grafica del semaforo que intentara hacer varios cambios de color consecutivos.
# Si su funcion trabaja correctamente, vera los cambios correctos en el semaforo. Tambien se despliegan los cambios de color en la consola.


# red -> gree
# gree -> yellow
# yellow -> red
def siguienteColor(color):
    traficlights_colors = ["RED", "YELLOW", "GREEN"]

    if color == traficlights_colors[0]:
        return traficlights_colors[2]
    elif color == traficlights_colors[2]:
        return traficlights_colors[1]
    elif color == traficlights_colors[1]:
        return traficlights_colors[0]
    else:
        return "GRAY"

user_color = input("Ingrese un color: ").upper()
print("El siguiente color es: ", siguienteColor(user_color))
    

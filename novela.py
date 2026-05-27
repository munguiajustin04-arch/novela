import time
print("hola quieres comenzar esta novela?")
respuesta = input("Escribe 'si' para comenzar o 'no' para salir: ").strip().lower()
if respuesta == "si":
    print("¡Genial! Comencemos la novela.")
    print("te despiertas en un trancente lugar, no sabes cómo llegaste ahí, pero sientes una presencia extraña a tu alrededor.")
    time.sleep(2)
    print("De repente, una figura amigable  aparece frente a ti. Es un ser misterioso con ojos brillantes y una sonrisa cálida.")
    time.sleep(2)
    print("?: bienvenido a este lugar ¿cómo te llamas?")
    nombre = input("Escribe tu nombre: ").strip().title()
    print(f"?: Encantado de conocerte, {nombre}. Este lugar es un refugio para aquellos que buscan respuestas y aventuras.")
    time.sleep(2)
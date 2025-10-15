import random

def ordenador_decide_jugada():
    opciones = ["piedra", "papel", "tijeras"]
    res = random.choice(opciones)
    return res

def usuario_decide_jugada():
    eleccion_usuario = input("Elige piedra, papel o tijeras: ")
    while eleccion_usuario not in ["piedra", "papel", "tijeras"]:
        eleccion_usuario = input("Opción no válida, por favor elige piedra, papel o tijeras: ")
    return eleccion_usuario

def determina_ganador(jugada_usuario, jugada_ordenador):
    if jugada_usuario == jugada_ordenador:
        return "¡Empate!"
    elif jugada_usuario == "piedra" and jugada_ordenador == "tijeras":
        return "¡Ganaste!"
    elif jugada_usuario == "tijera" and jugada_ordenador == "papel":
        return "¡  Ganaste!"
    elif  jugada_usuario == "papel" and jugada_ordenador == "piedra":
        return "¡Ganaste!"
    else:
        return "¡Perdiste!"

def jugar():
    print("Bienvenido al asombroso y trepidante juego de Piedra, Papel o Tijeras")
    jug_us = usuario_decide_jugada()
    jug_or = ordenador_decide_jugada()
    print(f"El ordenador ha elegido: {jug_or}. {determina_ganador(jug_us, jug_or)}")

def jugar_torneo():
    nm = input("Así que tenemos un nuevo contendiente.. ¿Cuál es tu nombre? ")
    print(f"Bienvenidos, damas y caballeros, al torneo de Piedra, Papel o Tijeras! En la esquina derecha, nuestro campeón invicto, el ordenador!\n Y en la esquina izquierda, recien llegad@, {nm}!\n ¿Preparados? ¡Que comiencen los juegos!")
    win = 0
    loss = 0
    while win < 3 and loss < 3:
        jug_us = usuario_decide_jugada()
        jug_or = ordenador_decide_jugada()
        print(f"El ordenador ha elegido: {jug_or}. {determina_ganador(jug_us, jug_or)}")
        if determina_ganador(jug_us, jug_or) == "¡Ganaste!":
            win += 1
        elif determina_ganador(jug_us, jug_or) == "¡Perdiste!":
            loss += 1
    if win == 3: 
        print(f"¡Y tenemos un nuevo campeón, damas y caballeros, un aplauso para {nm}!")
    else:
        print(f"Y el ordenador sigue siendo el campeón invicto, ¡mejor suerte la próxima vez, {nm}!")
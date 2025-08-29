import random

# Estrategia:
# - Guarda el historial del oponente
# - Usa patrones de frecuencia y predicción simple
# - Adapta jugadas para ganar al movimiento más probable del oponente

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    # Si hay pocas jugadas, jugar aleatorio para variar
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # Predicción simple: mirar las últimas 3 jugadas
    last3 = "".join(opponent_history[-3:])
    patterns = {}
    for i in range(len(opponent_history) - 3):
        seq = "".join(opponent_history[i:i+3])
        next_move = opponent_history[i+3]
        if seq == last3:
            patterns[next_move] = patterns.get(next_move, 0) + 1

    # Si encontramos patrón
    if patterns:
        predicted = max(patterns, key=patterns.get)
    else:
        # fallback: usar el más frecuente en todo el historial
        predicted = max(set(opponent_history), key=opponent_history.count)

    # Elegir movimiento ganador contra lo predicho
    ideal_response = {"R": "P", "P": "S", "S": "R"}
    return ideal_response[predicted]

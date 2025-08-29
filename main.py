from RPS import player
from RPS_game import play, quincy, abbey, kris, mrugesh

if __name__ == "__main__":
    # Prueba rápida contra todos los bots
    print("Prueba contra quincy:")
    play(player, quincy, 1000)
    print("Prueba contra abbey:")
    play(player, abbey, 1000)
    print("Prueba contra kris:")
    play(player, kris, 1000)
    print("Prueba contra mrugesh:")
    play(player, mrugesh, 1000)

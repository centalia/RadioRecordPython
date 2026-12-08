from stations import Radio
from player import Player

radio = Radio("api.json")
player = Player()

def fuck():
    print("Пошел нахуй")

def play_help():
    print(f"Введи play [номер станции от 1 до {radio.how_many_stations()}]")
try:
    while True:
        user_input = input(">").strip()

        if not user_input:
            continue

        user_input_parts = user_input.split(maxsplit=1)
        user_command = user_input_parts[0].lower()

        if user_command == "play":
            if len(user_input_parts) < 2:
                play_help()
            else:
                try:
                    s = radio.get_station(int(user_input_parts[1]))
                    if s is not None:
                        try:
                            player.play(s.url)
                            print(f"Now Playing: {s.name}")
                        except FileNotFoundError:
                            print('run sudo pacman -S mpv')
                    else:
                        fuck()
                        play_help()
                except ValueError:
                    fuck()
                    play_help()
        elif user_command == "list":
            radio.list()
        elif user_command == "stop":
            player.stop()
            print("Stoping")
        elif user_command == "quit":
            print("Quit")
            break
        elif user_command == "help":
            pass
        else:
            print("I don't known command")
finally:
    player.stop()
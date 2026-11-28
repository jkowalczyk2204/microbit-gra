from microbit import *
import radio

# Długie nazwy graczy
PLAYERS = ["Gracz1", "Gracz2", "Gracz3", "Gracz4", "Gracz5", "Gracz6"]
API_URL = "https://microbit-ranking.onrender.com/api/scores"

radio.on()
radio.config(group=67)

player_idx = 0
score = 0
playing = False
start_time = 0

display.scroll(PLAYERS[player_idx], wait=False, loop=True)

while True:
    if not playing:
        # Przycisk B zmienia gracza: najpierw pokazuje szybko jego numer, a potem pełną nazwę
        if button_b.was_pressed():
            player_idx = (player_idx + 1) % len(PLAYERS)
            display.show(str(player_idx + 1))
            sleep(400)
            display.scroll(PLAYERS[player_idx], wait=False, loop=True)

        # Przycisk A zatwierdza aktywnego gracza i startuje 5-sekundową rundę
        if button_a.was_pressed():
            playing = True
            score = 1
            start_time = running_time()
            display.show(Image.HEART)
    else:
        if button_a.was_pressed():
            score += 1

        # Po 5 sekundach (5000 ms) koniec rundy i wysyłka wyniku
        if running_time() - start_time >= 5000:
            playing = False
            current_player = PLAYERS[player_idx]
            display.scroll(str(score))

            message = "id:{};wynik:{};adres API:{}".format(current_player, score, API_URL)
            radio.send(message)

            # Powrót do wyświetlania aktywnego gracza
            display.scroll(PLAYERS[player_idx], wait=False, loop=True)

    sleep(10)

# 5-Sekundowy Wyścig (Arcade Challenge)

Gra zręcznościowa na płytkę micro:bit z przesyłaniem wyników drogą radiową i tabelą wyników na żywo w internecie.

`Micro:bit (gra) → Radio → Micro:bit (brama) → USB → Komputer (Python) → API → Baza danych (Firebase) → Strona WWW`

## Działanie

1. **Micro:bit (gra)**  
   Gracz wybiera swój identyfikator (`Gracz1` – `Gracz6`) przyciskiem **B**, a następnie uruchamia rundę przyciskiem **A** i przez 5 sekund klika tak szybko, jak potrafi. Po zakończeniu gry płytka pokazuje wynik na ekranie LED i wysyła go drogą radiową (wbudowany moduł Radio na grupie 67) do bramy komunikacyjnej.

2. **Micro:bit (brama) + Komputer**  
   Drugi micro:bit (brama podłączona przez USB do komputera PC) odbiera surowy tekst z radia i przekazuje go przez port szeregowy do skryptu w Pythonie. Skrypt rozdziela dane, pakuje je do formatu JSON i wysyła metodą HTTP POST pod wskazany adres API.

3. **Backend i Baza danych (API + Firebase)**  
   Serwer API napisany w Pythonie (FastAPI) odbiera żądanie z wynikiem, dodaje aktualną datę oraz godzinę i zapisuje rekord w bazie danych Firebase (Cloud Firestore). Udostępnia też listę 10 najlepszych wyników.

4. **Strona WWW (ranking na żywo)**  
   Strona internetowa (HTML, TailwindCSS, JavaScript) cyklicznie odpytuje serwer (HTTP GET / JSON) i na bieżąco aktualizuje tabelę najlepszych graczy bez konieczności odświeżania strony.

---

## Baza danych

Do zapisywania wyników służy nierelacyjna baza danych **Firebase (Cloud Firestore)** w chmurze.

Dane trafiają do kolekcji **`scores`**, gdzie każdy dokument reprezentuje pojedynczy wynik gracza i zawiera 3 pola:
- `id` – identyfikator gracza (tekst).
- `wynik` – zdobyte punkty (liczba).
- `created_at` – data i godzina zapisania wyniku (znacznik czasu).

Baza przyjmuje nowe dokumenty z serwera, sortuje je malejąco według pola `wynik` i zwraca 10 najlepszych wyników na stronę WWW.

---

## Szczegóły techniczne

- **Komunikacja radiowa (Micro:bit → Brama, grupa 67):** wysyłanie sformatowanego ciągu znaków przez wbudowany moduł Radio w micro:bicie:  
  `"id:<wartość>;wynik:<wartość>;adres API:<wartość>"`
- **Komunikacja z serwerem (PC → API, HTTP POST, typ danych JSON):**
  - `POST /api/scores` – przyjmuje ciało żądania w formacie:  
    `{ "id": "<wartość>", "wynik": "<wartość>" }`
  - `GET /api/leaderboard` – zwraca w formacie JSON listę 10 najlepszych graczy.
- **Użyte technologie:** micro:bit (MicroPython, Radio), Python, FastAPI, Firebase (Cloud Firestore), Render, HTML, TailwindCSS, JavaScript, GitHub Pages.
- **Uwaga dotycząca hostingu:** serwer API na platformie Render działa w darmowym planie i przechodzi w stan uśpienia po 15 minutach bezczynności (pierwsze wybudzenie trwa ok. 40–50 sekund).

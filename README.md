# Nokturn 2057

Gra akcji 2D w przeglądarce. Czarno-białe miasto w deszczu, a kolor mają tylko energia i zagrożenie. Scenografia i postacie powstały w Blenderze, ruch pochodzi z nagrań żywych ludzi.

![Bohater wbiega po schodach na dachy](opis/schody.jpg)

![Walka na dachach](opis/walka.jpg)

## Jak zagrać

Gra wczytuje pliki, więc potrzebuje małego serwera (samo otwarcie `index.html` z dysku nie wystarczy):

```
python3 -m http.server 8000
```

Potem otwórz <http://localhost:8000/>.

| Klawisz | Działanie |
|---|---|
| A, D lub strzałki | bieg |
| Shift | spacer |
| W lub spacja | skok, drugi raz: salto |
| S | zejście z platformy |
| J | cios |
| U | podrzut, w powietrzu zrzut |
| K | wiązka energii |
| L | blok, z kierunkiem unik |
| T | ukłon |
| C | lista kombinacji |
| Esc | pominięcie przejścia |

Na telefonie pojawiają się przyciski dotykowe.

## Co jest w środku

- cztery poziomy: ulica, Aleja pod Torami, Dachy, Nabrzeże
- trzy przejścia między nimi, każde ze skrętem o 90° i inną pracą kamery (Ustawienia → „Zobacz przejście”)
- dwanaście kombinacji i dwanaście wspomnień (perków)
- trzy rodzaje przeciwników: agent Organizacji, porządkowy i Egzekutor
- regulowana głębia paralaksy

## Układ plików

| Miejsce | Zawartość |
|---|---|
| `gra/` | gotowa gra, można ją wystawić na dowolnym serwerze |
| `gra/gra.js` | zasady: poziomy, walka, przeciwnicy, kamera, rysowanie |
| `gra/postacie.js` | szkielet, przejścia między ruchami, płaszcz, rysowanie postaci (WebGL) |
| `gra/ui.js` | klawisze, ekrany, dźwięk, filmy przejść |
| `warsztat/ruch/` | nagrania ruchu i skrypt, który robi z nich ruchy postaci |
| `warsztat/blender/` | modele, scenografia, tła i filmy |
| `testy/` | autopilot, który przechodzi całą grę |

## Jak coś przebudować

Potrzebne: Python 3 z pakietami `bpy numpy scipy opencv-python pillow`, Node i ffmpeg.

```
# ruch postaci
cd warsztat/ruch && python3 ruchy.py && python3 ../dane.py

# modele postaci
cd warsztat/blender && python3 modele.py && python3 ../dane.py

# tła: g = ulica, m d p n = plany paralaksy
python3 tlo.py g m d p n
python3 swiat.py g h         # końcówka ulicy, Aleja pod Torami
python3 swiat2.py h i j      # końcówka alei, Dachy, Nabrzeże
python3 swiat2.py c          # panorama za dachami
python3 eksport.py           # obróbka i zapis do gra/

# przejście: ruch, klatki, film (róg: P i prz.py, schody: P2 albo P3 i prz2.py)
node scena.js P2 aP2
python3 prz2.py P2 fP2 0:238 1600
python3 prfin.py fP2 ../../gra/przejscie2.mp4
```

Bez karty graficznej jedna klatka przejścia liczy się około 7 sekund, a całe przejście około pół godziny.

Test: `python3 testy/test_gry.py` (potrzebny `playwright`).

## Źródła

Ruch: [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu), w wersji BVH z repozytorium [una-dinosauria/cmu-mocap](https://github.com/una-dinosauria/cmu-mocap). Baza powstała dzięki finansowaniu NSF EIA-0196217.

Kroje pisma: Barlow Condensed i Big Shoulders Display (Google Fonts).

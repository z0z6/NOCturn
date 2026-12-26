# NOCturn

Gra akcji 2D w przeglądarce. Czarno-białe miasto w deszczu, a kolor mają tylko energia i zagrożenie. Bohater nosi inteligentne okulary i lekki egzoszkielet, z którego wysuwają się ostrza. Scenografia i postacie powstały w Blenderze, ruch pochodzi z nagrań żywych ludzi.

![Bohater wbiega po schodach na dachy](opis/schody.jpg)

![Walka na moście](opis/walka.jpg)

![Pociąg wjeżdża na Stację Cisza](opis/metro.jpg)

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

- sześć poziomów: ulica, Aleja pod Torami, Dachy, Nabrzeże, Stacja Cisza, Most
- pięć przejść między nimi, każde ze skrętem i inną pracą kamery (Ustawienia → „Zobacz przejście”)
- dwanaście kombinacji i dwanaście wspomnień (perków)
- zmienna pogoda: mżawka, ulewa, podmuchy na dachach, wichura na moście, a w metrze sam wiatr z pyłem i gazetami
- regulowana głębia paralaksy

### Przeciwnicy

| Kto | Jak walczy | Co na niego działa |
|---|---|---|
| Człowiek Organizacji | pałka, wypad z dystansu | wszystko |
| Porządkowy | mocne ciosy, zasłania się | ciężkie ciosy |
| Goniec | przeskakuje nad głową i tnie w plecy | cięcie przy lądowaniu |
| Strzelec | celuje laserem i strzela | idealny blok albo cios odsyła pocisk |
| Tarczownik | tarcza zatrzymuje wszystko z przodu | podrzut, kop okrężny, finiszer, atak od tyłu |
| Dron | strzela z góry albo pikuje | skok i cios, wiązka |
| Egzekutor | młot i fala uderzeniowa | uniki, blok |
| Dyrygent | serie, wypady, fala po ziemi, wzywa drony | skok nad falą, blok |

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
python3 swiat3.py k q w      # Stacja Cisza: peron, ściana za torami, pociąg
python3 swiat3.py r s        # Most i miasto za rzeką
python3 dron.py              # obrazek drona
python3 eksport.py           # obróbka i zapis do gra/

# przejście: ruch, klatki, film (róg: P i prz.py, schody: P2 albo P3 i prz2.py, metro: P4 albo P5 i prz3.py)
node scena.js P2 aP2
python3 prz2.py P2 fP2 0:238 1600
python3 prfin.py fP2 ../../gra/przejscie2.mp4
```

Gdy zmienia się tylko wygląd bohatera, nie trzeba liczyć całych klatek przejść po schodach. `STARE=katalog python3 prz2.py …` bierze gotowe klatki i liczy sam prostokąt wokół niego (około sekundy na klatkę).

Okładka: `node scena.js T aT && python3 ujhd.py T hT 0 12 && python3 post.py hT/0000.png`.

Bez karty graficznej jedna klatka przejścia liczy się około 7 sekund, a całe przejście około pół godziny.

Test: `python3 testy/test_gry.py` (potrzebny `playwright`).

## Źródła

Ruch: [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu), w wersji BVH z repozytorium [una-dinosauria/cmu-mocap](https://github.com/una-dinosauria/cmu-mocap). Baza powstała dzięki finansowaniu NSF EIA-0196217.

Kroje pisma: Barlow Condensed i Big Shoulders Display (Google Fonts).

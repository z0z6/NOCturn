# NOCturn

Gra akcji 2D w przeglądarce. Czarno-białe miasto roku 2057 w deszczu, a kolor mają tylko energia i zagrożenie. Bohater nosi inteligentne okulary i lekki egzoszkielet, z którego wysuwają się zakrzywione ostrza. Scenografia i postacie powstały w Blenderze, ruch pochodzi z nagrań żywych ludzi.

![Bohater wbiega po schodach na dachy](opis/schody.jpg)

![Podwójna wiązka na moście](opis/walka.jpg)

![Zarządca wzywa marionetki na Stacji Cisza](opis/metro.jpg)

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
| P | zapis i odczyt gry |
| Esc | pominięcie przejścia |

Na telefonie pojawiają się przyciski dotykowe.

## Co jest w środku

- sześć poziomów: ulica, Aleja pod Torami, Dachy, Nabrzeże, Stacja Cisza, Most
- pięć przejść między nimi, każde ze skrętem i inną pracą kamery (Ustawienia → „Zobacz przejście”)
- dwanaście kombinacji i dwanaście wspomnień (perków)
- cztery frakcje przeciwników, każda walczy inaczej
- konta graczy, autozapis, trzy miejsca zapisu i zapis do pliku
- ruch powietrzny nad miastem i hologramy
- zmienna pogoda: mżawka, ulewa, podmuchy na dachach, wichura na moście, a w metrze sam wiatr z pyłem i gazetami
- regulowana głębia paralaksy

### Wiązka energii

Wychodzi z nadgarstka i biegnie dokładnie wzdłuż przedramienia. Bohater staje w wykroku i wyciąga rękę do celu:

1. najpierw celuje w najbliższego kroczącego przeciwnika, którego widać na ekranie w stronę patrzenia,
2. gdy takiego nie ma, strzela prosto w najbliższego drona,
3. gdy z przodu nie ma nikogo i nie trzymasz kierunku, odwraca się do wroga za plecami.

Ze wspomnieniem „Podwójna wiązka” staje przodem w szerokim rozkroku, rozkłada ręce i strzela w obie strony naraz. Każda ręka celuje osobno.

### Przeciwnicy

| Frakcja | Kto | Jak walczy | Co na niego działa |
|---|---|---|---|
| Organizacja | Człowiek Organizacji | pałka, wypad z dystansu | wszystko |
| | Cień | znika i tnie zza pleców | cios, gdy się pojawi |
| | Łącznik | walizka osłania innych (tylko 35% obrażeń) | pokonać go pierwszego; trafiony gubi osłonę na chwilę |
| Siły Porządkowe | Porządkowy | mocne ciosy, zasłania się | ciężkie ciosy |
| | Tarczownik | tarcza zatrzymuje wszystko z przodu | podrzut, kop okrężny, finiszer, atak od tyłu |
| | Łowca | cyborg, seria trzech strzałów z działka | idealny blok odsyła pocisk, unik |
| | Taran | szarża przez pół ekranu, tratuje też swoich | uskok: po szarży jest odsłonięty |
| TANT | Szpon | skok z daleka i seria cięć | zejście z drogi, cios po lądowaniu |
| | Plujka | żrące kałuże, po śmierci wybucha i rani innych | zabić ją w tłumie, nie stać w czerwonym |
| Zarządcy | Cenzor | pierścień odwraca kierunki na 3 sekundy | blok albo unik w chwili, gdy pierścień dochodzi |
| | Zarządca | zniewala, wzywa marionetki | uderzanie w klawisze uwalnia i rani go; unik i blok chronią |
| pozostali | Goniec | przeskakuje nad głową i tnie w plecy | cięcie przy lądowaniu |
| | Strzelec | celuje laserem i strzela | idealny blok albo cios odsyła pocisk |
| | Dron | strzela z góry albo pikuje | wiązka, skok i cios |
| | Egzekutor | młot i fala uderzeniowa | uniki, blok |
| | Dyrygent | serie, wypady, fala po ziemi, wzywa drony | skok nad falą, blok |

### Konta i zapisy

- Konto to nazwa i, jeśli chcesz, PIN. Każdy gracz ma własne zapisy, ustawienia i rekordy.
- Autozapis działa na początku każdej fali, po wyborze wspomnienia i po wejściu na nowy poziom. Można go wyłączyć w Ustawieniach.
- Klawisz P otwiera trzy miejsca zapisu. W czasie walki zapisuje się początek fali.
- Bez konta gra się jako gość; po założeniu konta postępy gościa przechodzą na nie.
- Wszystko leży w pamięci przeglądarki na jednym urządzeniu. „Zapisz do pliku” i „Wczytaj z pliku” przenoszą konto gdzie indziej. PIN nie szyfruje zapisów, chroni tylko przed pomyłką i ciekawskimi.

## Układ plików

| Miejsce | Zawartość |
|---|---|
| `gra/` | gotowa gra, można ją wystawić na dowolnym serwerze |
| `gra/gra.js` | zasady: poziomy, walka, przeciwnicy, kamera, rysowanie |
| `gra/postacie.js` | szkielet, przejścia między ruchami, płaszcz, rysowanie postaci (WebGL) |
| `gra/ui.js` | klawisze, ekrany, filmy przejść |
| `gra/zapis.js` | konta graczy, autozapis, miejsca zapisu, plik zapisu |
| `warsztat/ruch/` | nagrania ruchu i skrypt, który robi z nich ruchy postaci |
| `warsztat/blender/` | modele, scenografia, tła i filmy |
| `testy/` | autopilot, który przechodzi całą grę, i test wiązki, frakcji, kont i zapisów |

## Jak coś przebudować

Potrzebne: Python 3 z pakietami `bpy numpy scipy opencv-python pillow`, Node i ffmpeg.

```
# ruch postaci
cd warsztat/ruch && python3 ruchy.py && python3 ../dane.py

# modele postaci
cd warsztat/blender && python3 modele.py && python3 ../dane.py
python3 modele.py szp,plu && python3 ../dane.py    # tylko wybrane typy, reszta zostaje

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

# film wstępny: ujęcia A, B, C i złożenie z dźwiękiem
node scena.js A aA && python3 ujecia2.py A fA 0:124 6     # tak samo B (0:82) i C (0:66)
python3 dzwiek.py && python3 zloz.py
```

`SRODEK=65` przed `python3 prz.py …` liczy środek ujęcia w mniejszym rozmiarze (procenty). Końce, które stykają się z grą, są zawsze pełne, a całość trwa ponad dwa razy krócej.

Gdy zmienia się tylko wygląd bohatera, nie trzeba liczyć całych klatek przejść po schodach. `STARE=katalog python3 prz2.py …` bierze gotowe klatki i liczy sam prostokąt wokół niego (około sekundy na klatkę).

Okładka: `node scena.js T aT && python3 ujhd.py T hT 0 12 && python3 post.py hT/0000.png`.

Bez karty graficznej jedna klatka przejścia liczy się około 7 sekund, a całe przejście około pół godziny.

Testy: `python3 testy/test_gry.py` i `python3 testy/test_funkcji.py` (potrzebny `playwright`).

## Źródła

Ruch: [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu), w wersji BVH z repozytorium [una-dinosauria/cmu-mocap](https://github.com/una-dinosauria/cmu-mocap). Baza powstała dzięki finansowaniu NSF EIA-0196217.

Kroje pisma: Barlow Condensed i Big Shoulders Display (Google Fonts).

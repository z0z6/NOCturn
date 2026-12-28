# NOCturn: notatki do pracy

Nazwę gry piszemy zawsze „NOCturn”, a bohatera „NOCK” (czyt. „nok”). Ustalenia fabularne są w `FABULA.md`; nazw i fabuły nie wymyślamy za właściciela.

Z właścicielem rozmawiamy po polsku, prostymi słowami. Nazwy w kodzie też są polskie.

## Styl, którego się trzymamy
- Czerń, biel i szarości; kolor (cyjan `#00d2ff`, czerwień) tylko w energii i zagrożeniu.
- Przewaga jasnych i pośrednich tonów, bogato zdetalizowane miejsca, paralaksa z suwakiem.
- Ruch płynny, z nagrań; bohater łysy, w wąskich inteligentnych okularach i jasnym płaszczu z lekkim egzoszkieletem (szyny na rękach i nogach, segmenty na plecach), w walce z lekko pochyloną głową, w spoczynku wyprostowany i rozluźniony.
- Ostrza bohatera są przedłużeniem przedramion: wysuwają się z prowadnic nad grzbietem dłoni (`egzo()` w `plaszcz_t.py`, w grze `tip` w `postacie.js`). Są zagięte ku wewnętrznej stronie dłoni jak sierp (krawędź tnąca od środka), żeby w ruchu zagarniały, i doginają się w zamachu: `gie` w `uklad()`, samo wygięcie robi shader (`uG`). Model ostrza jest prosty.
- Miasto jest futurystyczne: panele, kapsuły, hologramy, pojazdy na poduszce, kolej magnetyczna (`jutro.py`). Bez cegieł, drabinek i kół.
- Organizacja nosi fedory (nie kapelusze kowbojskie). Nie kopiujemy znanych postaci.

## Jak to działa
- `gra/rozdzialy.js`: 10 rozdziałów po 5 starć. `ETAP` (0–49) to starcie, `MI` to miejsce (numer w `POZ`), `etap(i)` ustawia oba, `poziom(n)` samo miejsce. Zapisy pamiętają `ETAP` w polu `po` i kolejność wieżowców w `wie`.
- `filmDalej()` mówi, czy następne starcie łączy gotowe ujęcie (kolejne miejsce w tym samym rozdziale); inaczej `ciecie()` pokazuje kartę rozdziału albo wjazd na dach.
- Dach (`dach:1` w `POZ`): po ostatniej fali wejście na `MASZT` uruchamia `s.grom` (`krokGrom` w `fabula.js`), moc z `MOCE`.
- Wspomnienie wybiera się raz na starcie, między falami jest `oddech()`.
- Film wstępny: `#vi` jest kadrowany tak samo jak `rysujFilm()`, a ostatnia klatka ujęcia S15 to pierwszy kadr gry (`stan.kx`=6,9, w `intro.py` `KX`=2,9 od bohatera). Napisy lektora (`NAPISY`) wypisuje `warsztat/dzwiek/intro.py`.
- `gra/gra.js`: `POZ` to lista miejsc. Każdy ma `kafle` (tła po 12,8 m), `dl`, `plat` [od, do, wysokość], `lampy`, `fale` [x, [przeciwnicy], mnożnik życia Egzekutora], a od drugiego także `wej` (przejście, które do niego prowadzi) i ewentualnie `tyl` (własna warstwa za poziomem). `pog` to pogoda: `d` deszcz, `w` stały wiatr, `p` podmuchy, `pyl`, `sm` śmieci. Ten sam wiatr (`WIATR`) porusza płaszczami.
- Przeciwnicy: `TYP` (życie, szybkość, zasięg), `CI` (ciosy), `WYB` (który cios), `RADY` (podpowiedź przy pierwszym spotkaniu). Nowe modele dopisuje się do `TYPY` i `BAZA` w `modele.py` oraz do `SKALA` i `BAZA` w `postacie.js`. Dron nie ma szkieletu (`c` jest puste), rysuje go `rysujDrony()`.
- Frakcje: Organizacja (`org`, `cien`, `lac`), Siły Porządkowe (`por`, `tar`, `cyb`, `trn`), TANT (`szp`, `plu`), Zarządcy (`cen`, `zar`). Modele w `frakcje_t.py`, zachowanie w `NOWE` w `gra.js` (zwraca 1, gdy samo obsłużyło klatkę), rysowanie w `rysujFrakcje()`. `gro` zapala czerwony znak ostrzeżenia, `al` to widoczność, `mar` wskazuje Zarządcę marionetki.
- Wymiary: `WZROST` w `modele.py` musi być równy `SKALA` w `postacie.js`, a `PAS1` pierwszej liczbie `l` w `PLASZCZ`.
- Wiązka: `namierz()` wybiera cele, `lufy()` co klatkę podaje rękom kierunek, `strzelec()` w `postacie.js` ustawia ręce, `wylot()` zwraca początek i kierunek. Wiązka jest rysowana co klatkę z `wylot()`, więc nie może rozjechać się z ręką.
- Zapisy (`zapis.js`): cały dostęp do pamięci idzie przez `SKLAD`. Po zmianie kształtu zapisu podnieś `v` w `migawka()` i `poprawny()`. kolejność: `gra.js`, `rozdzialy.js`, `fabula.js`, `zapis.js`, `ui.js`, `pad.js`.
- Pad (`pad.js`): `padKrok()` co klatkę czyta pad i albo steruje walką (`graPada`), albo chodzi po oknach (`menuPada`). Układy przycisków są w `UKLADY`, własne w `SKLAD` pod `pad.uk`. Nowe okno trzeba dopisać do `OKNA` i `WYJSCIE`. `K.an` to szybkość biegu z gałki, `PAD.on` mówi, czy podpowiedzi mają być z pada (`nazwaA()`).
- Tarczę i celowanie ustawia wprost `ramie()` w `postacie.js`, reszta ciała idzie z nagrania.
- `MOC()`: przez pierwsze pięć starć wrogowie są co starcie o 9% twardsi, potem o 3%.
- `wej`: `film`, `x` i `faza` bohatera w ostatniej klatce, `lewo` (granica planszy), `kroki` i `wol` (chwile dźwięków). `x` i `faza` pochodzą z ostatniego wpisu `a*/meta.json`, `kroki` z wydruku `KROKI` w `prz2.py` i `prz3.py`.
- Wszystkie poziomy stoją w jednym świecie w Blenderze: macierze `TT`, `T3`, `T4`, `T5`, `T6` w `swiat.py`, `swiat2.py` i `swiat3.py`.
- Tła: rzut równoległy, 120 px na metr, kafel 1536×900, stopy 150 px od dołu, pochylenie 7°.
- Przejście zaczyna się przy `ROG`=66 m w fazie biegu 0. Pierwsza i ostatnia klatka filmu muszą pokrywać się z grą. Kamera dojeżdża do ostatnich ułamków sekundy, dlatego przenikanie na końcu trwa tylko 0,2 s (`okno`).

## Pułapki
- W `prz3.py` grupy obiektów znikają i pojawiają się (`pokaz()`), gdy kamera patrzy w inną stronę. Po zmianie kamery trzeba sprawdzić te chwile.
- Po `ruchy.py` albo `modele.py` zawsze uruchom `warsztat/dane.py`, bo gra czyta `gra/dane.json`.
- Zmiana wyglądu bohatera nie zmienia gotowych filmów; trzeba je wyrenderować od nowa.
- Nie licz dwóch renderów naraz: na dwóch rdzeniach trwa to dłużej niż po kolei.
- `bpy` wywraca się na trójkątach o zerowym polu; filtruje je `model()` w `ujecia2.py`.
- `use_persistent_data` pomija zmiany `hide_render`; obiekty trzeba odsuwać, a nie ukrywać.
- Chromium z Playwrighta nie odtwarza H.264; do testu przejść zamień mp4 na webm.
- Skrypty z `warsztat/blender` uruchamiaj z tego katalogu.

## Przed wysłaniem
`python3 testy/test_gry.py` i `python3 testy/test_funkcji.py` muszą skończyć się napisem OK.

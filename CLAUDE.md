# Nokturn 2057: notatki do pracy

Z właścicielem rozmawiamy po polsku, prostymi słowami. Nazwy w kodzie też są polskie.

## Styl, którego się trzymamy
- Czerń, biel i szarości; kolor (cyjan `#00d2ff`, czerwień) tylko w energii i zagrożeniu.
- Przewaga jasnych i pośrednich tonów, bogato zdetalizowane miejsca, paralaksa z suwakiem.
- Ruch płynny, z nagrań; bohater łysy, w jasnym płaszczu, w walce z lekko pochyloną głową, w spoczynku wyprostowany i rozluźniony.
- Organizacja nosi fedory (nie kapelusze kowbojskie). Nie kopiujemy znanych postaci.

## Jak to działa
- `gra/gra.js`: `POZ` to lista poziomów. Każdy ma `kafle` (tła po 12,8 m), `dl`, `plat` [od, do, wysokość], `lampy`, `fale` [x, [przeciwnicy], mnożnik życia Egzekutora], a od drugiego także `wej` (przejście, które do niego prowadzi) i ewentualnie `tyl` (własna panorama).
- `wej`: `film`, `x` i `faza` bohatera w ostatniej klatce, `lewo` (granica planszy), `kroki` i `wol` (chwile dźwięków). `x` i `faza` pochodzą z ostatniego wpisu `a*/meta.json`, `kroki` z wydruku `KROKI` w `prz2.py`.
- Wszystkie poziomy stoją w jednym świecie w Blenderze: macierze `TT`, `T3`, `T4` w `swiat.py` i `swiat2.py`.
- Tła: rzut równoległy, 120 px na metr, kafel 1536×900, stopy 150 px od dołu, pochylenie 7°.
- Przejście zaczyna się przy `ROG`=66 m w fazie biegu 0. Pierwsza i ostatnia klatka filmu muszą pokrywać się z grą. Kamera dojeżdża do ostatnich ułamków sekundy, dlatego przenikanie na końcu trwa tylko 0,2 s (`okno`).

## Pułapki
- Po `ruchy.py` albo `modele.py` zawsze uruchom `warsztat/dane.py`, bo gra czyta `gra/dane.json`.
- Zmiana wyglądu bohatera nie zmienia gotowych filmów; trzeba je wyrenderować od nowa. Film wstępny (`film.mp4`) pokazuje jeszcze wcześniejszy kształt głowy.
- `bpy` wywraca się na trójkątach o zerowym polu; filtruje je `model()` w `ujecia2.py`.
- `use_persistent_data` pomija zmiany `hide_render`; obiekty trzeba odsuwać, a nie ukrywać.
- Chromium z Playwrighta nie odtwarza H.264; do testu przejść zamień mp4 na webm.
- Skrypty z `warsztat/blender` uruchamiaj z tego katalogu.

## Przed wysłaniem
`python3 testy/test_gry.py` musi skończyć się napisem OK.

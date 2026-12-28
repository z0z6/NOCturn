/* Fabuła gry: 10 rozdziałów po 5 starć. Starcie to walka od jednej animacji do następnej.
   Tu dopisuje się nazwy i fabułę; reszta gry czyta wszystko z tego pliku.

   n     nazwa rozdziału; dopóki jest null, na ekranie widać tylko „Rozdział 2”
   opis  jedno zdanie na karcie rozdziału
   s     pięć starć: [miejsce, odmiana, fale]
         miejsce: 0 Ulica, 1 Aleja, 2 Dachy, 3 Nabrzeże, 4 Stacja Cisza, 5 Most, 6 dach wieżowca
         Kolejne miejsca w rozdziale (0→1→2...) łączy gotowe ujęcie z obrotem kamery, a 5→6 to wjazd na dach.
         odmiana: '' jak zawsze, 'u' ulewa, 'm' mgła, 'a' awaria prądu
         fale: kolejne fale po „/”. Przeciwnicy po skrótach z TYP w gra.js. Cyfry i B to ludzie frakcji, do której należy
         najbliższy wieżowiec (patrz WIEZE): 1 zwykły, 2 sprytny, 3 osłona, 4 ciężki, B dowódca. null: fale wpisane w POZ. */
const ROZDZIALY=[
 {n:'Ups! Nie tędy droga',opis:'Miasto już wie, że tu jesteś. Uciekaj.',s:[[0,'',null],[1,'',null],[2,'',null],[3,'',null],[4,'',null]]},
 // droga do pierwszego wieżowca
 {n:null,opis:null,s:[[1,'m','1 1 gon/2 1 1/org str 1/3 2 1/4 1 2'],[2,'u','dron 1 dron/szp szp 1/2 dron 3 1/4 dron 2'],[3,'','plu 1 1/3 str 2/szp plu szp/4 1 2 1'],[4,'a','2 1 2/gon 3 1 1/cen 2 1/szef 1'],[5,'','1 2 dron/3 4 1/szp szp plu/2 2 4 dron']]},
 {n:null,opis:null,s:[[0,'u','1 1 2/szp gon szp/3 1 str 1/plu 2 1/4 2 1'],[1,'a','gon 1 gon/2 2 1/4 3 1/str str 1 2/szp plu 4'],[2,'','dron dron 2/3 1 1 dron/szp 2 szp/4 dron 2 1'],[3,'m','plu szp plu/2 3 1 1/tar str 2/4 4 1'],[4,'','1 2 3/szp gon plu/2 cen 1 1/szef*1.1 2']]},
 {n:null,opis:null,s:[[2,'a','2 dron 1/szp szp gon/3 4 dron/2 2 str 1'],[3,'u','1 3 2/plu plu szp/4 2 str/szp gon 4 1'],[4,'m','2 cen 1/3 1 2 gon/szp szp plu/4 3 2'],[5,'u','dron 2 dron/4 1 1 3/plu szp 2/4 2 dron 1'],[6,'','1 2 1/3 4 2/B 1']]},
 // drugi wieżowiec
 {n:null,opis:null,s:[[0,'a','1 1 1/2 szp 1/3 str 1 1/4 2/szef*1.1 1 2'],[1,'u','2 1 gon/plu szp 1/4 1 3/str 2 2/szp szp 4 1'],[2,'m','dron 1 1/2 dron 3/szp plu szp/4 2 dron 1'],[3,'','plu 2 1/3 4 1/tar szp str/2 2 4 plu'],[4,'a','cen 1 2/szp szp gon/3 2 4/2 cen 1 1 3']]},
 {n:null,opis:null,s:[[1,'','1 2 1 gon/3 str 2/szp plu szp/4 1 2/4 3 2 1'],[2,'u','dron 2 dron/1 4 3/szp szp 2/dron dron 4 2'],[3,'a','plu 1 2/4 3 str/szp gon plu 1/tar 2 4 1'],[4,'','2 2 1/cen 3 szp/4 1 plu 2/szef*1.2 2 1'],[5,'m','1 3 dron/4 2 str/szp plu szp gon/2 4 cen 1']]},
 {n:null,opis:null,s:[[2,'','2 dron 3 1/szp 4 dron/plu szp 2/4 4 dron 2'],[3,'m','1 2 3 1/plu plu 4/szp str 2 szp/4 tar 2 plu'],[4,'u','2 cen 2/3 4 1 1/szp szp plu gon/4 cen 3 2'],[5,'a','dron 2 dron 1/4 str 3/szp plu 2 szp/4 4 2 dron'],[6,'','2 1 3/4 2 str/B 2 1']]},
 // trzeci wieżowiec: tu piorun jest dość silny
 {n:null,opis:null,s:[[0,'m','1 2 1 gon/szp plu szp/3 4 1/str 2 2 1/szef*1.2 3 2'],[1,'u','2 1 3/4 gon 1/szp szp plu 2/str cyb 4/4 2 3 1'],[2,'a','dron dron 2 1/3 4 szp/plu szp 2 dron/4 4 2'],[3,'','plu 3 2 1/szp tar szp/4 str 2 1/4 plu 2 szp'],[4,'m','cen 2 1 1/szp gon szp plu/3 4 2/szef*1.2 cen 2']]},
 {n:null,opis:null,s:[[1,'a','2 2 1 gon/3 4 str/szp plu szp 1/4 2 cen/4 3 2 2'],[2,'m','dron 2 3 dron/szp szp 4/plu 2 1 dron/4 4 dron 3'],[3,'u','plu szp 2/4 3 1 str/tar szp plu 2/4 4 2 1'],[4,'a','2 cen 3 1/szp szp gon plu/4 2 str/szef*1.3 4 2'],[5,'','dron 4 2/3 str 2 1/szp plu szp cen/4 4 3 2']]},
 {n:null,opis:null,s:[[2,'u','2 dron 4 1/szp plu szp dron/3 4 2 1/4 4 2 dron'],[3,'a','plu 2 3 1/szp tar szp plu/4 str 2 2/4 4 3 plu'],[4,'','cen 2 4/szp szp plu gon/3 4 2 cen/szef*1.4 2 4'],[5,'u','dron 4 dron 2/3 str 4 1/szp plu szp cen/4 4 2 3 dron'],[6,'','2 4 3/szp 4 2 str/B 2 4']]}];
/* Trzy wieżowce. Gracz wybiera, od którego zaczyna. Piorun jest za słaby na dwóch pierwszych, wystarcza na trzecim. */
const WIEZE={
 ORG:{n:'Wieża Organizacji',kto:'Fedory, cienie i cisza',szef:'Dyrygent',r:{1:'org',2:'cien',3:'lac',4:'por',B:'dyr'}},
 SP:{n:'Twierdza Sił Porządkowych',kto:'Pancerze, tarcze i działka',szef:'Egzekutor',r:{1:'por',2:'cyb',3:'tar',4:'trn',B:'szef*1.5'}},
 ZAR:{n:'Iglica Zarządców',kto:'Fale, które sięgają głowy',szef:'Zarządca',r:{1:'gon',2:'cen',3:'str',4:'cyb',B:'zar'}}},MOCE=[38,61,100];
const ILE=ROZDZIALY.length*5,ETAPY=ROZDZIALY.flatMap((r,i)=>r.s.map(([m,o,f],j)=>({r:i,j,m,o,f}))),NAJ=['Wieża','ORG','SP','ZAR'].slice(1);
/* co mówi lektor w filmie: [od, do, tekst] w sekundach */
const NAPISY=[
 [1.0, 6.41, "Rok 2052. Ośrodek badawczy, gdzieś na Ziemi."],
 [6.8, 14.78, "Dzięki splątaniu kwantowemu człowiek może zniknąć tutaj i w tej samej chwili pojawić się na drugim końcu kosmosu."],
 [15.6, 19.12, "Dziś kolej na najlepszego z nich. Nazywa się NOCK."],
 [22.5, 26.62, "Cel: stacja orbitalna, krążąca wokół planety Nibiru."],
 [27.5, 29.94, "Wszystko jest dopięte na ostatni guzik."],
 [30.2, 31.15, "Trzy…"],
 [31.2, 32.18, "Dwa…"],
 [32.2, 33.13, "Jeden…"],
 [33.15, 34.14, "Skok!"],
 [35.6, 39.32, "I wtedy komputery kwantowe się pomyliły. O włos."],
 [40.9, 44.62, "Wysłaliśmy naszego człowieka nie tam, gdzie trzeba."],
 [48.9, 53.42, "Rok 2057. Inna rzeczywistość."],
 [53.8, 57.93, "Ale NOCK to zawodowiec. Wie, co robić, gdy coś pójdzie nie tak."],
 [57.95, 65.62, "Kopia pamięci odszyfrowana. Nazywasz się NOCK. Jesteś skoczkiem. Skok na stację Nibiru się nie udał."],
 [65.7, 73.03, "Żeby wrócić, potrzebujesz ogromnej energii. Złap piorun na dachu jednego z trzech najwyższych wieżowców."],
 [73.05, 79.93, "Miasto już wie, że tu jesteś. Nie daj się złapać. Nikt stąd nie może trafić do naszego świata."],
 [80.85, 82.75, "NOCK: Ups! Nie tędy droga."]];

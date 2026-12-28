/* NOCturn: otoczenie to rendery, postacie są modelami na żywo (postacie.js), tu jest gra i składanie obrazu */
const M=120,H0=830,STOPA=150,{abs,sin,cos,min,max,PI,floor,random,sign,atan2,hypot}=Math;
const $=i=>document.getElementById(i),cv=$('g'),g=cv.getContext('2d'),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp=(v,a,b)=>max(a,min(b,v)),lerp=(a,b,u)=>a+(b-a)*u,rr=(a,b)=>a+random()*(b-a),smo=u=>u*u*(3-2*u);
const CY='#00d2ff',CJ='#d9fbff',RE='#ff1240';
/* poziomy leżą prostopadle jeden za drugim, łączą je ujęcia z obrotem kamery
   pog: pogoda; d: gęstość deszczu, w: stały wiatr, p: siła podmuchów (m/s, plus wieje w prawo), pyl: drobinki, sm: śmieci
   tyl: własna warstwa za poziomem (k: obrazy, f: szybkość przesuwu, x0: miejsce, w którym zgadza się z ujęciem, v: ruch w pionie) */
const POZ=[{kafle:['g0','g1','g2','g3','g4','g5'],dl:76.8,plat:[[7,8.95,1.36],[18.05,21.7,2.06],[29.05,37.35,2.55],[31.05,35.35,4.7],[44,45.1,1.1],[45.15,46.35,2.3],[52,57.4,2.55]],lampy:[11.4,26,39.2,49.8],pog:{d:.5,w:-.8,p:1.4,pyl:0,sm:.25},
    fale:[[9.5,['org','org']],[19.5,['org','por','org']],[30,['gon','cien','org']],[41,['por','lac','org','org']],[51,['szef','cien','org']]]},
  {n:'Aleja pod Torami',wej:{film:'przejscie.mp4',x:10.094,faza:.5985,kroki:[.13,.63,1.1,2.1,3.03,3.47,3.93,4.43,4.87],wol:[2.1,3.03]},kafle:['h0','h1','h2','h3','h4','h5'],dl:76.8,plat:[[15.15,18.65,2.25],[18.9,20,1.1],[26.65,30.3,2.06],[36.45,44.75,2.55],[38.45,42.75,4.7],[49.4,50.5,1.1],[51,56.4,2.55]],lampy:[9.4,22.8,35.2,47.4,60.2],pog:{d:1.75,w:-1.2,p:1.2,pyl:0,sm:0},
    fale:[[16.5,['cyb','org','org']],[26,['gon','trn','gon']],[35.5,['str','cyb','org','por']],[45.5,['trn','lac','cyb','gon']],[53.5,['szef','trn','cyb'],.9]]},
  {n:'Dachy',wej:{film:'przejscie2.mp4',x:19.579,faza:0.2614,lewo:4.6,kroki:[0.1,0.47,0.97,1.43,2.23,2.83,3.27,3.73,4.2,4.7,5.27,5.73,6.23,6.7,7.2,7.67],wol:[3.7,5.6]},kafle:['i0','i1','i2','i3','i4','i5'],dl:76.8,tyl:{k:['c0','c1','c2','c3'],f:.4184,x0:21.07,v:.6},plat:[[14.4,17,1.2],[22.25,25.95,2.44],[26.1,27.2,1.1],[37.05,45.35,2.55],[39.05,43.35,4.7],[50.25,54.15,2.17],[56.4,59,1.2]],lampy:[9,20.6,34.6,47.6,59.6],pog:{d:.3,w:1.6,p:7,pyl:.35,sm:.5},
    fale:[[25.5,['dron','org','dron','cien']],[35.5,['szp','dron','szp']],[45.5,['cyb','dron','cien','dron','lac']],[54,['szef','dron','szp','dron']]]},
  {n:'Nabrzeże',wej:{film:'przejscie3.mp4',x:14.234,faza:0.1214,lewo:4.6,kroki:[0.1,0.47,0.97,1.57,2.23,2.87,3.43,3.9,4.37,4.83,5.33,5.8,6.3,6.8],wol:[2.6,4.6]},kafle:['j0','j1','j2','j3','j4','j5'],dl:76.8,plat:[[15.4,20.8,2.55],[21.2,22.3,1.1],[25.15,28.65,2.25],[37,38.1,1.1],[38.4,43.8,2.55],[46.25,49.9,2.06],[52.85,61.15,2.55],[54.85,59.15,4.7]],lampy:[8.6,22.4,37.6,48.6,60.4],pog:{d:1.15,w:-3,p:2.5,pyl:0,sm:.15},
    fale:[[20,['plu','szp','org']],[30,['tar','plu','szp','gon']],[40.5,['tar','trn','str','plu']],[52,['szef','szp','plu','szp']]]},
  {n:'Stacja Cisza',wej:{film:'przejscie4.mp4',x:20.591,faza:.2322,lewo:4.6,kroki:[0.1,0.47,0.97,1.57,2.07,2.6,3.23,3.7,4.17,4.63,5.1,5.6,6.07,6.57,7.03,7.53,8.03,8.5],wol:[1.2,5.2]},kafle:['k0','k1','k2','k3','k4','k5'],dl:76.8,tyl:{k:['q0','q1','q2','q3','q4','q5'],f:.8465,x0:22.085,v:.95,max:1},pociag:1,przod:0,plat:[[15.5,16.6,1.1],[17,20.6,2.4],[25.2,27.4,2],[33.05,41.35,2.55],[35.05,39.35,4.2],[46,48.4,1.2],[49.8,52.8,2.25],[56.4,59,1.2]],lampy:[8.65,21.45,34.25,47.05,59.85],pog:{d:0,w:.9,p:1.6,pyl:1,sm:1},
    fale:[[26.5,['cen','gon','org','org']],[36,['szp','cen','plu','szp']],[46,['tar','cien','cen','lac','gon']],[55.5,['zar','cien','cyb']]]},
  {n:'Most',wej:{film:'przejscie5.mp4',x:21.763,faza:.5405,lewo:4.6,kroki:[0.1,0.47,0.97,1.57,2.03,2.33,2.77,3.23,3.7,4.17,4.73,5.57,6.1,6.6,7.07,7.57,8.03,8.53],wol:[1.1,2.9,5.6]},kafle:['r0','r1','r2','r3','r4'],dl:64,tyl:{k:['s0','s1','s2','s3'],f:.35,x0:23.257,v:.4},przod:'most',plat:[[23.9,25.5,1.43],[28.2,29.3,1.1],[31.6,32.7,1.1],[32.95,44.05,2.95],[48.25,51.9,2.06],[54,59.4,2.55]],lampy:[9.4,21.6,33.8,46.6,60.2],pog:{d:.75,w:3.5,p:8,pyl:.5,sm:.7},
    fale:[[27.5,['str','trn','cien','cen']],[37.5,['dron','cyb','lac','dron','szp']],[46.5,['plu','szp','cen','tar','cyb','cien']],[55,['dyr','cen','dron']]]},
  {n:'Dach wieżowca',dach:1,kafle:['v0','v1','v2','v3','v4'],dl:64,tyl:{k:['x0','x1','x2'],f:.2,x0:0,v:.3},przod:0,plat:[[12,17.5,2.2],[20.6,21.75,1.15],[22.4,28,2.55],[31.2,32.4,1.2],[33,39,2.55],[34,38,4.25],[42.6,45.2,1.3]],lampy:[],pog:{d:1.5,w:4,p:7,pyl:0,sm:0},fale:[[9,['org']],[25,['org']],[40,['org']]]}];
const MASZT=54;
/* miejsce to tło i platformy (POZ), etap to jedno z 50 starć (rozdzialy.js); to samo miejsce wraca z inną pogodą i innymi wrogami */
let PO=POZ[0],MI=0,ETAP=0,ODM='',WIE=null,PLAT=PO.plat,LAMPY=PO.lampy,FALE=PO.fale;
const poziom=n=>{MI=n;ODM='';PO=POZ[n];PLAT=PO.plat;LAMPY=PO.lampy;FALE=PO.fale},LEWO=()=>PO.wej?.lewo||.8;
const MOC=()=>1+.09*min(ETAP,5)+.03*max(0,ETAP-5);   // ze starcia na starcie wrogowie są twardsi i biją mocniej
const kolej=()=>WIE||NAJ,wieza=(e=ETAP)=>e<5?null:kolej()[min(2,floor((ETAPY[e].r-1)/3))];   // przy którym wieżowcu toczy się starcie
function etap(i){ETAP=clamp(i|0,0,ILE-1);const E=ETAPY[ETAP];poziom(E.m);ODM=E.o;if(E.f){const R=WIEZE[wieza()||'ORG'].r,X=PO.fale.map(f=>f[0]);FALE=E.f.split('/').map((t,k)=>{let mn=1;const L=t.trim().split(/\s+/).map(q=>{const[a,b]=(R[q]||q).split('*');if(b)mn=+b;return a});return[X[min(k,X.length-1)],L,mn]})}
  if(ODM=='u')PO={...PO,pog:{...PO.pog,d:PO.pociag?0:PO.pog.d+.9,p:PO.pog.p+2}};if(ODM=='a')LAMPY=LAMPY.filter((_,k)=>k%3==1)}
/* czy następne starcie łączy z tym gotowe ujęcie */
const filmDalej=(e=ETAP)=>{const a=ETAPY[e],b=ETAPY[e+1];return b&&a.r==b.r&&b.m==a.m+1&&b.m<6?POZ[b.m].wej:null};
let IM={},W=1280,H=H0,S=1,gleb=1,tryb='wstep',stan;
/* ---------- wczytywanie ---------- */
const PLIKI=['n0','d0','d1','m0','m1','m2','g0','g1','g2','g3','g4','g5','w0','w1','dr',...POZ.slice(1).flatMap(p=>[...p.kafle,...(p.tyl?.k||[])]),'p0','wo','ws','wz'];
async function wczytaj(){let n=0;const c=PLIKI.length+3,krok=x=>{n++;$('pas').style.width=n/c*100+'%';return x},pl=(f,t)=>fetch(f).then(r=>{if(!r.ok)throw f;return r[t]()}).then(krok);
  const[a,b,d]=await Promise.all([pl('ruch.json','json'),pl('modele.json','json'),pl('dane.json','json'),...PLIKI.map(k=>new Promise((ok,zle)=>{const i=new Image;i.onload=()=>ok(krok());i.onerror=()=>zle(k);i.src=k+'.webp';IM[k]=i}))]);
  const baj=t=>Uint8Array.from(atob(t),z=>z.charCodeAt(0)).buffer;RU=a;MO=b;RB=new Int16Array(baj(d.ruch));MB=baj(d.modele);NP=MO.paski;glStart()}
/* ---------- dźwięk z syntezy ---------- */
let ac,gl,szum,cisza=false,gD,gW,fW;
function audio(){if(ac)return;try{ac=new(window.AudioContext||webkitAudioContext)()}catch{return}gl=ac.createGain();gl.gain.value=cisza?0:.5;gl.connect(ac.destination);const n=ac.sampleRate*2,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=random()*2-1;szum=b;
  const r=ac.createBufferSource();r.buffer=b;r.loop=true;const f=ac.createBiquadFilter();f.type='bandpass';f.frequency.value=3200;f.Q.value=.35;gD=ac.createGain();gD.gain.value=.045;r.connect(f).connect(gD).connect(gl);r.start();
  {const r=ac.createBufferSource();r.buffer=b;r.loop=true;fW=ac.createBiquadFilter();fW.type='bandpass';fW.frequency.value=320;fW.Q.value=1.1;gW=ac.createGain();gW.gain.value=0;r.connect(fW).connect(gW).connect(gl);r.start(0,.7)}
  for(const[h,a]of[[41.2,.13],[41.5,.11],[61.8,.05]]){const o=ac.createOscillator(),q=ac.createGain(),lf=ac.createBiquadFilter();o.type='sawtooth';o.frequency.value=h;lf.type='lowpass';lf.frequency.value=150;q.gain.value=a;o.connect(lf).connect(q).connect(gl);o.start()}}
function sz(f0,f1,t,v,q=1){if(!ac)return;const s=ac.createBufferSource(),f=ac.createBiquadFilter(),a=ac.createGain(),n=ac.currentTime;s.buffer=szum;f.type='bandpass';f.Q.value=q;f.frequency.setValueAtTime(f0,n);f.frequency.exponentialRampToValueAtTime(f1,n+t);a.gain.setValueAtTime(v,n);a.gain.exponentialRampToValueAtTime(.001,n+t);s.connect(f).connect(a).connect(gl);s.start(n,random());s.stop(n+t)}
function ton(f0,f1,t,v,k='sine'){if(!ac)return;const o=ac.createOscillator(),a=ac.createGain(),n=ac.currentTime;o.type=k;o.frequency.setValueAtTime(f0,n);o.frequency.exponentialRampToValueAtTime(f1,n+t);a.gain.setValueAtTime(v,n);a.gain.exponentialRampToValueAtTime(.001,n+t);o.connect(a).connect(gl);o.start(n);o.stop(n+t)}
const DZ={grzmot(v=1){if(!ac)return;sz(170,38,2.6,1.1*v,.5);sz(60,30,3.4,1.2*v,.6);setTimeout(()=>sz(120,34,1.8,.7*v,.5),260)},ciach(){sz(900,5200,.16,.5,1.4)},traf(m=1){sz(2600,300,.18,.8*m,.7);ton(150,42,.22,.8*m)},blok(){ton(1900,1250,.3,.22,'triangle');ton(2870,2100,.22,.14,'triangle');sz(5000,2500,.09,.5)},wiazka(){ton(1500,170,.34,.22,'sawtooth');sz(4000,700,.3,.5)},krok(){sz(420,160,.07,.32)},skok(){sz(500,1500,.14,.25)},lad(){sz(300,90,.13,.6);ton(90,45,.12,.4)},boli(){ton(210,70,.25,.5,'square');sz(900,200,.2,.6)},huk(){ton(85,26,.7,1);sz(700,60,.6,1,.5)},ostrz(){ton(880,990,.12,.07,'square')},strzal(){ton(1250,120,.16,.3,'square');sz(5200,900,.14,.6)},mierzy(){ton(1500,1500,.05,.06,'square')},psi(){ton(110,620,.5,.3,'triangle');ton(116,640,.55,.22,'sine');sz(300,2400,.4,.25,3)},laduje(){ton(70,240,.7,.22,'triangle');ton(73,250,.7,.16,'sine')},cien(){sz(2200,180,.32,.45,1.2);ton(240,60,.3,.18)},ryk(){ton(170,62,.42,.4,'sawtooth');sz(700,220,.4,.45,1.4)},plucie(){sz(500,1700,.12,.5,2);ton(320,110,.14,.25,'square')},syk(){sz(5200,2600,.28,.16,.8)},pociag(){sz(90,140,3.4,1.1,.5);sz(700,1500,2.6,.4,.6);sz(1600,500,3.2,.25,.8)}};
/* ---------- stan gry ---------- */
const nowy=()=>({pl:{c:new Cialo('boh'),nr:1,y:-.12,x:4,z:0,vx:0,vz:0,f:1,on:1,a:'stoi',t:0,hp:100,en:100,cb:0,cbt:0,skoki:0,inv:0,blk:0,garda:0,uni:0,biel:0,buf:null},wr:[],cz:[],bl:[],sm:[[],[]],wi:[],na:[],kx:5,ky:0,zm:1,zt:1,wst:0,po:[],kal:[],psi:[],kol:[],wia:0,poc:null,tp:0,stop:0,sl:1,st:0,fala:0,cios:0,ct:0,czas:0,koniec:0,pok:0,pw:[],styl:0,ruchy:[],lz:0,zw:0,wyb:0,pk:[],cel:'Idź w prawo'});
const TYP={org:{hp:46,v:2.1,vb:5,rg:1.42,dm:9,cd:1.5,n:'Człowiek w kapeluszu',h:1.95,k:1},por:{hp:84,v:1.7,vb:4.1,rg:1.45,dm:13,cd:1.8,n:'Porządkowy',h:2,k:.65,t:1},szef:{hp:520,v:1.5,vb:3.3,rg:2.25,dm:24,cd:2.1,n:'Egzekutor',h:2.75,k:.12,t:1,sz:1},
  gon:{hp:38,v:3.1,vb:6.4,rg:1.25,dm:8,cd:1.1,n:'Goniec',h:1.8,k:1.1},str:{hp:42,v:1.9,vb:4.4,rg:1.5,dm:14,cd:2.2,n:'Strzelec',h:1.95,k:1},tar:{hp:92,v:1.35,vb:2.9,rg:1.5,dm:14,cd:2,n:'Tarczownik',h:2,k:.5,t:1},
  dron:{hp:24,v:0,vb:0,rg:0,dm:9,cd:2.4,n:'Dron',h:.35,k:1,lata:1},dyr:{hp:640,v:2.2,vb:5.6,rg:1.95,dm:17,cd:1.25,n:'Dyrygent',h:1.95,k:.15,t:1,sz:1},
  // Organizacja
  cien:{hp:58,v:2.2,vb:5.4,rg:1.4,dm:12,cd:1.6,n:'Cień',h:2,k:.9},lac:{hp:52,v:1.8,vb:4.4,rg:1.3,dm:8,cd:2.2,n:'Łącznik',h:1.9,k:1},
  // Siły Porządkowe
  cyb:{hp:96,v:1.8,vb:4.6,rg:1.5,dm:7,cd:2.5,n:'Łowca',h:2,k:.6,t:1},trn:{hp:150,v:1.3,vb:3,rg:1.7,dm:15,cd:2.7,n:'Taran',h:2.15,k:.3,t:1},
  // TANT
  szp:{hp:72,v:2.6,vb:6,rg:1.55,dm:9,cd:1.4,n:'Szpon',h:1.8,k:.9},plu:{hp:64,v:1.3,vb:2.8,rg:1.3,dm:9,cd:2.3,n:'Plujka',h:1.7,k:.8},
  // Zarządcy
  cen:{hp:70,v:1.7,vb:4,rg:1.6,dm:9,cd:2.6,n:'Cenzor',h:2,k:.9},zar:{hp:560,v:2,vb:4,rg:1.6,dm:12,cd:1.8,n:'Zarządca',h:2.3,k:.12,t:1,sz:1}};
/* podpowiedź pokazuje się raz, gdy nowy rodzaj wroga pojawia się pierwszy raz */
const RADY={gon:['Goniec przeskakuje za plecy. Tnij, gdy ląduje',0],str:['Strzelec: idealny blok albo cios odsyła pocisk',0],tar:['Tarczownik: podbij go %U albo zajdź od tyłu',0],dron:['Dron: skocz i tnij albo użyj wiązki',0],dyr:['Dyrygent: przeskakuj falę, blokuj serie',0],
  cien:['Organizacja. Cień znika i wraca za plecami: tnij, gdy się pojawi',0],lac:['Organizacja. Łącznik osłania innych: pokonaj go pierwszego',0],
  cyb:['Siły Porządkowe. Łowca strzela serią: blokuj albo rób unik',0],trn:['Siły Porządkowe. Taran szarżuje: uskocz, a się odsłoni',0],
  szp:['TANT. Szpon skacze z daleka: zejdź mu z drogi i tnij',0],plu:['TANT. Plujka zostawia żrące kałuże i wybucha po śmierci',0],
  cen:['Zarządcy. Cenzor odwraca kierunki: blokuj albo rób unik przez pierścień',0],zar:['Zarządcy. Gdy cię zniewoli, uderzaj w klawisze, żeby się uwolnić',0]};
const K={l:0,p:0,d:0,b:0,u:0,s:0},KIE=()=>(K.p-K.l)*(stan.pl.odw>0?-1:1);   // Cenzor potrafi odwrócić kierunki
/* ciosy: [początek trafienia, od kiedy wolno łączyć, siła, zasięg, krok w przód, następny] w sekundach */
const ATAK={c1:{b:13,h:[.2],l:.31,d:15,r:2.05,v:2.4,n:'c2'},c2:{b:-15,h:[.22],l:.33,d:17,r:2.1,v:2.8,n:'c3'},c3:{b:13,h:[.2],l:.31,d:17,r:2.1,v:2.6,n:'c4'},c4:{b:-20,h:[.35],l:.58,d:34,r:2.25,v:3.6,n:'c1',m:1},
  seria:{b:10,h:[.12,.26,.4,.55],l:.66,d:9,r:2.1,v:2,n:'c4'},wyrzut:{h:[.27],l:.37,d:17,r:2.1,v:2.4,up:8},doskok:{h:[.3],l:.46,d:24,r:2.35,v:0,n:'c2',m:1},
  pow:{h:[.18],l:.28,d:12,r:1.95,v:2.6,n:'mlyn',p:1},mlyn:{h:[.12,.32],l:.37,d:9,r:1.8,v:2,n:'pow3',p:1,w:1},pow3:{h:[.24],l:.36,d:22,r:2,v:2,n:'pow',p:1,m:1,dol:1},
  // finiszery kombinacji
  wir:{h:[.14,.29,.44],l:.58,d:14,r:2.05,v:1.6,w:1,n:'c1',m:1},kop:{h:[.3],l:.5,d:26,r:2.1,v:2.6,n:'c1',m:1,kop:1,nog:19},sruba:{h:[.3,.48],l:.62,d:16,r:2,v:6.5,n:'c2',m:1,w:1,nog:15},riposta:{b:-16,h:[.17],l:.34,d:30,r:2.5,v:6,n:'c2',m:1}};
/* wspomnienia (perki): trzy szkoły po cztery */
const PERKI={dlugie:['o','Długie ostrza','Ciosy sięgają o jedną czwartą dalej.'],lancuch:['o','Łańcuch','Co trzeci celny cios przeskakuje wyładowaniem na dwóch pobliskich wrogów.'],finisz:['o','Zimna krew','Finiszery kombinacji zadają o połowę większe obrażenia.'],kat:['o','Kat','Egzekucja działa już poniżej połowy życia wroga i leczy cię.'],
  powidok:['r','Powidok','Po uniku zostaje twoje odbicie, które po chwili wybucha.'],skok3:['r','Trzeci skok','Dostajesz dodatkowy skok, a ciosy z powietrza są mocniejsze.'],refleks:['r','Zimny refleks','Unik w ostatniej chwili spowalnia wrogów i oddaje energię.'],grom:['r','Grom','Fala po zrzucie i gilotynie sięga dwa razy dalej.'],
  lustro:['e','Lustro','Idealny blok odsyła cios i rani napastnika.'],glod:['e','Głód','Od dziesiątego ciosu z rzędu każdy celny cios leczy.'],wiazka2:['e','Podwójna wiązka','Wiązka leci w obie strony i kosztuje połowę energii.'],skora:['e','Twardy płaszcz','Otrzymujesz o jedną trzecią mniej obrażeń.'],
  // wzmocnienia: gdy szkoła nie ma już nowych wspomnień; można je brać wiele razy
  wzo:['o','Ostrzejsze ostrza','Ciosy i wiązka są o 8% mocniejsze.',1],wzr:['r','Lżejszy krok','Ciosy wrogów ranią cię o 5% słabiej.',1],wze:['e','Pojemne ogniwo','Energia wraca o 12% szybciej.',1]};
const ma=k=>stan.pk.includes(k),ileMa=k=>stan.pk.reduce((n,q)=>n+(q==k),0),progE=()=>ma('kat')?.5:.32,RANGI=[[20,'Iskra'],[45,'Płomień'],[70,'Pożar'],[92,'NOCturn']],ranga=()=>RANGI.filter(r=>stan.styl>=r[0]).length,poznane=new Set;
const kombo=(k,n)=>{poznane.add(k);napis(stan.pl.x,stan.pl.z+2.45,n,CJ)};
/* ciosy przeciwników: o: dźwięk ostrzeżenia, h0–h1: zawieszony zamach, l: wypad, t: chwile trafienia, v: szybkość wypadu */
const CI={o1:{o:.2,h0:.25,h1:.38,l:.42,t:[.5],v:3.2},o2:{o:.2,h0:.25,h1:.38,l:.42,t:[.5],v:3.2},o3:{o:.16,h0:.22,h1:.32,l:.32,t:[.47],v:9},o4:{o:.2,h0:.25,h1:.37,l:.4,t:[.48,.9],v:3},
  p1:{o:.26,h0:.32,h1:.46,l:.46,t:[.55],v:3.4},p2:{o:.24,h0:.3,h1:.44,l:.45,t:[.55],v:3.4},p3:{o:.24,h0:.28,h1:.4,l:.43,t:[.52,.98],v:3.2},mlot:{o:.3,h0:.44,h1:.6,l:.66,t:[.765],v:4.4},mlot2:{o:.34,h0:.46,h1:.6,l:.64,t:[.77],v:4.2},c1:{o:.03,h0:.05,h1:.13,z:.76,l:.14,t:[.2],v:5.5},c2:{o:.03,h0:.05,h1:.14,z:.76,l:.15,t:[.22],v:5.5},seria:{o:.02,h0:.03,h1:.09,z:.84,l:.1,t:[.12,.26,.4,.55],v:3.4},
  t1:{o:.2,h0:.2,h1:.31,l:.34,t:[.42],v:4.2},t2:{o:.3,h0:.3,h1:.43,l:.44,t:[.52],v:4.6},t3:{o:.06,h0:.08,h1:.15,z:.8,l:.14,t:[.17,.42,.63,.88],v:3.6}},WYB={org:['o1','o2','o4'],por:['p1','p2','p3'],szef:['mlot','mlot','mlot2'],gon:['c1','c2','c1'],str:['o1','o2','o1'],tar:['p1','p3','p2'],dyr:['o3','seria','o4'],cien:['o1','o2','o4'],lac:['o1','o2','o1'],cyb:['p1','p2','p1'],trn:['p1','p2','p3'],szp:['t1','t2','t3'],plu:['t1','t2','t1'],cen:['o1','o2','o4']},TRAF=.4;
const gra=(o,a,t=0)=>{o.a=a;o.t=t;o.tr=0;o.nr=(o.nr||0)+1},dlg=o=>o.a=='traf'?TRAF:dl(KLIP(o,o.k||'boh')),kon=o=>o.t>=dlg(o)-.012;
function pod(x,z,vz){let r=0;for(const[a,b,h]of PLAT)if(x>a-.12&&x<b+.12&&z>=h-.02&&h>r)r=h;return r}
/* ---------- efekty ---------- */
function odlam(x,z,n,c,v=5,d=0){const s=stan;for(let i=0;i<n&&s.cz.length<260;i++){const a=rr(0,2*PI),q=rr(.2,1)*v;s.cz.push({x,z,vx:cos(a)*q+d*rr(1,4),vz:sin(a)*q+2,r:rr(2,8),a,w:rr(-12,12),t:0,l:rr(.35,.95),c:c||[CY,CJ,'#fff','#000'][i%4]})}}
const blysk=(x,z,r,c=CY)=>stan.bl.push({x,z,r,c,t:0,a:random()*6});
function wstrzas(v){drgaj(v);if(!RM)stan.wst=max(stan.wst,v)}
const napis=(x,z,t,c='#fff')=>stan.na.push({x,z,t,c,u:0});
/* ---------- bohater ---------- */
const WALKA=p=>p.a in ATAK||p.a=='zrzut'||p.a=='promien'||p.a=='laduj'&&p.t<.26;
function bufor(k){if(tryb!='gra'||stan.grom)return;const p=stan.pl;if(p.zn>0){p.zn-=.24;p.c.uderz(rr(-5,5),rr(-5,5));odlam(p.x+rr(-.3,.3),p.z+1+rr(-.5,.5),3,CJ,3);if(p.zn<=0)uwolnij(1);return}p.buf=k;p.bt=.3}
function wykonaj(k){const s=stan,p=s.pl;if(p.hp<=0||p.zn>0)return true;const at=ATAK[p.a],wolny=!WALKA(p)&&p.a!='traf'&&p.uni<=0,k0=KIE(),nast=at&&p.t>=at.l;
  if(k=='skok'){if(p.a=='traf'||at&&!p.tr||p.a=='zrzut')return false;
    if(!p.on){const e=s.wr.find(e=>e.hp>0&&abs(e.x-p.x)<1.15&&abs(e.z+.6-p.z)<1.5);if(e){p.vz=7.2;p.skoki=1;p.sz=0;p.uni=0;gra(p,'salto');if(!e.on)e.vz=min(e.vz,-1);e.c?.uderz(6);if(e.T.lata)trafienie(e,12,{d:p.f});DZ.skok();blysk(p.x,p.z+.1,70,'#fff');return true}}
    if(p.on||p.skoki<(ma('skok3')?3:2)){const bieg=p.on&&abs(p.vx)>3;p.vz=p.on?7.6:7.1;p.skoki=p.on?1:p.skoki+1;gra(p,p.on?(bieg?'skok2':'wgore'):'salto');p.on=0;p.sz=0;p.uni=0;DZ.skok();if(p.skoki>1)odlam(p.x,p.z,5,'#fff',1.6)}return true}
  if(k=='unik'){if(p.a=='traf'||p.uni>0||!p.on&&p.sz)return false;p.f=k0||p.f;p.cf=0;p.kr=0;if(ma('powidok'))s.pw.push({x:p.x,z:p.z,t:0});if(p.on){p.uni=.5;p.inv=.46;gra(p,'slizg');p.vx=p.f*8}else{p.sz=1;p.uni=.24;p.inv=.24;gra(p,'szus');p.vx=p.f*12.5;p.vz=0;blysk(p.x-p.f*.4,p.z+1,80,'#fff')}DZ.skok();return true}
  if(k=='uklon'){if(wolny&&p.on&&abs(p.vx)<2)gra(p,'uklon');return true}
  const slizg=k=='cios'&&p.a=='slizg'&&p.on&&p.uni<.3&&p.uni>-.1;if(!wolny&&!nast&&!slizg)return false;if(k0)p.f=k0;cel(p);const lan=nast||p.cbt>0?p.kr|0:0;const blisko=s.wr.some(e=>e.hp>0&&(e.x-p.x)*p.f>0&&abs(e.x-p.x)<1.15);
  if(k=='cios'){let n;if(slizg){n='sruba';p.uni=0;p.inv=max(p.inv,.3);p.kr=1;kombo('sruba','Śruba')}else if(p.on&&p.kontra>0&&!at){n='riposta';p.kr=1;p.inv=max(p.inv,.3);kombo('riposta','Riposta')}else if(!p.on){n=at?.p&&at.n||'pow';p.kr=n=='pow'?1:n=='mlyn'?2:3;if(n=='pow3')poznane.add('taniec');p.vz=max(p.vz,1.5)}else{const po=nast?p.t-at.l:.66-p.cbt+.2;n=nast&&at.n||(p.cbt>0&&p.nast)||'c1';if(n=='c3'&&po>.1)n='seria';p.kr={c1:1,c2:2,c3:3,seria:3}[n]||0;if(n=='c4')poznane.add('sierpowe');if(n=='seria')poznane.add('seria')}p.po=0;gra(p,n);p.nast=ATAK[n].n;p.cbt=.72;p.vx=p.f*ATAK[n].v*(blisko?.22:1);DZ.ciach();return true}
  if(k=='ciezki'){p.po=0;if(!p.on){p.kr=0;p.gil=0;poznane.add('zrzut');gra(p,'zrzut');p.vz=2.2;DZ.ciach();return true}
    const o=s.wr.find(e=>e.hp>0&&e.hp<e.T.hp*progE()&&!e.T.sz&&!e.T.lata&&(e.x-p.x)*p.f>-.2&&abs(e.x-p.x)<2.1&&abs(e.z-p.z)<.8);
    if(o){gra(p,'c4');p.egz=o;p.inv=.9;p.vx=p.f*5;s.sl=.45;s.st=.6;s.zt=1.28;napis(p.x,p.z+2.5,'Egzekucja',CJ);poznane.add('egzekucja');if(ma('kat'))p.hp=min(100,p.hp+12)}
    else if(lan==2){gra(p,'wir');p.vx=p.f*(blisko?.5:2.2);p.inv=max(p.inv,.2);kombo('wir','Wir ostrzy')}else if(lan==3){p.on=0;p.skoki=1;p.vz=6.6;p.gil=1;p.inv=max(p.inv,.45);gra(p,'zrzut');p.vx=p.f*2.6;kombo('gilotyna','Gilotyna')}
    else if(k0){gra(p,'doskok');p.vx=p.f*3;p.inv=max(p.inv,.15)}else{gra(p,'wyrzut');p.vx=p.f*ATAK.wyrzut.v*(blisko?.3:1)}p.kr=0;p.cbt=0;DZ.ciach();return true}
  if(k=='wiazka'){const koszt=ma('wiazka2')?9:18;p.po=0;p.igl=0;
    if(p.on&&lan==2){gra(p,'kop');p.kr=0;p.cbt=0;p.vx=p.f*(blisko?.6:2.6);DZ.ciach();kombo('kop','Kop okrężny');return true}
    if(p.on&&lan==3){gra(p,'seria');p.kr=0;p.cbt=0;p.po=p.en>=koszt?1:0;if(p.po)p.en-=koszt;p.vx=p.f*(blisko?.4:2);DZ.ciach();kombo('nawalnica','Nawałnica');return true}
    if(p.en<koszt)return true;p.en-=koszt;if(!p.on&&at?.p&&p.kr>=2){p.igl=1;p.vz=max(p.vz,2.6);kombo('igly','Deszcz iskier')}p.kr=0;namierz(p,k0);gra(p,'promien');if(!p.on)p.vz=max(p.vz,1.2);return true}
  return true}
function cel(p){let b=null;for(const e of stan.wr)if(e.hp>0&&abs(e.x-p.x)<2.4&&abs(e.z-p.z)<1.6){const v=(e.x-p.x)*p.f>0?0:3;if(!b||abs(e.x-p.x)+v<b.v)b={e,v:abs(e.x-p.x)+v}}if(b&&!KIE())p.f=sign(b.e.x-p.x)||p.f}
/* celowanie wiązki. Najpierw kroczący w polu widzenia (na ekranie, w stronę patrzenia); gdy ich nie ma, najbliższy dron, prosto w niego.
   Bez wciśniętego kierunku bohater sam obróci się do wroga za plecami. Podwójna wiązka szuka celu osobno po każdej stronie. */
const wPolu=(e,F)=>e.hp>0&&!(e.al<.4)&&(e.x-stan.pl.x)*F>-.15&&abs(X(e.x)-W/2)<W/2+12;
function celWiazki(F){const s=stan,p=s.pl,L=s.wr.filter(e=>wPolu(e,F)).sort((a,b)=>abs(a.x-p.x)-abs(b.x-p.x));return L.find(e=>!e.T.lata)||L[0]||null}
function namierz(p,k0){p.tr=0;p.zam=[null,null];let e=celWiazki(p.f);p.dwa=ma('wiazka2')&&!p.igl;if(!e&&!k0&&!p.dwa&&(e=celWiazki(-p.f)))p.f=-p.f;
  p.cele=p.dwa?[celWiazki(1),celWiazki(-1)]:p.f>0?[null,e]:[e,null];p.wer=(p.dwa?'strzal2':'strzal').replace('strzal',p.on?'strzal':'strzalp');lufy(p)}
/* ręce: [lewa, prawa]. Jeden strzał oddaje ręka bliższa kamery, druga ją podpiera; dwa strzały: bohater stoi przodem, lewa celuje w prawo, prawa w lewo */
function lufy(p){const J=p.c.J,kier=[p.dwa?1:p.f,p.dwa?-1:p.f];p.przodem=p.dwa;p.lufy=[0,1].map(i=>{if(!p.dwa&&i!=(p.f>0?1:0))return{wsp:1};if(p.igl)return{d:[p.f*.78,-.62]};const e=p.cele[i];if(p.tr){const w=p.zam[i];if(w)return{d:w}}
    if(e&&e.hp>0){const S=J[i?10:6],a=e.x-S[0],b=e.z+(e.T.lata?0:e.T.h*.62)-S[2]*.99255-S[1]*.12187,l=hypot(a,b)||1;if(a*kier[i]>-.4)return{d:[a/l,b/l]}}return{d:[kier[i],0]}})}
/* strzał: promień wychodzi z nadgarstka i biegnie po osi przedramienia; trafia wszystko, co przetnie, aż do ziemi */
function pal(i){const s=stan,p=s.pl,w=p.c.wylot(i),F=sign(w.dx)||p.f;let l=13;if(w.dz<-.02)l=min(l,(w.z-.04)/-w.dz);p.zam[i]=[w.dx,w.dz];
  for(const e of s.wr){if(e.hp<=0||e.al<.4)continue;const cz=e.z+(e.T.lata?0:e.T.h*.55),a=e.x-w.x,b=cz-w.z,t=clamp(a*w.dx+b*w.dz,0,l),ox=w.x+w.dx*t-e.x,oz=w.z+w.dz*t-cz;if(a*F<-.3)continue;if(e.T.lata?hypot(ox,oz)<.5:abs(ox)<.45&&abs(oz)<e.T.h*.62){trafienie(e,e.T.lata?30:17,{kb:4.5,w:1,d:F});blysk(w.x+w.dx*t,w.z+w.dz*t,90)}}
  s.wi.push({reka:i,l,t:0});blysk(w.x,w.z,44,'#fff');if(l<12.9)s.bl.push({x:w.x+w.dx*l,z:.1,r:130,c:CY,t:0,a:0,k:1})}
const d0=(e,o)=>o.d||stan.pl.f;
/* odbity pocisk leci z powrotem do strzelca */
function odbij(q){const s=stan;q.od=1;const w=q.wl&&q.wl.hp>0?q.wl:null,v=30;if(w){const a=atan2(w.z+(w.T.lata?.1:1.1)-q.z,w.x-q.x);q.vx=cos(a)*v;q.vz=sin(a)*v}else{q.vx=-sign(q.vx)*v;q.vz=0}q.t=0;blysk(q.x,q.z,150,'#fff');odlam(q.x,q.z,10,CJ,5);DZ.blok();s.pl.en=min(100,s.pl.en+8)}
function trafienie(e,dm,o={}){const s=stan,p=s.pl;if(e.hp<=0||e.nt>0||e.al<.3)return;
  if(dm<900&&oslona(e)){dm*=.35;e.osl=.3;o={...o,kb:min(o.kb||3,1.5),m:0,up:0,kop:0}}
  if(e.k=='trn'){if(e.oglu>0)dm*=1.6;else if(!o.m&&(o.d||sign(e.x-p.x)||1)*e.f<0){dm*=.45;blysk(e.x+e.f*.4,e.z+1.3,70,'#fff');DZ.blok()}}
  if(e.T.lata){const d=o.d||p.f;e.hp-=dm;e.nt=.05;e.biel=.06;e.ogl=.55;e.cz=0;e.vx=d*5;e.vz=o.dol?-4:1.6;blysk(e.x,e.z,80);odlam(e.x,e.z,12,0,5,d);s.cios++;s.ct=1.9;s.styl=min(100,s.styl+4);s.stop=max(s.stop,.05);DZ.traf(.6);p.en=min(100,p.en+(o.w?0:5));if(!p.on){p.vz=max(p.vz,2);p.zaw=.5}
    if(e.hp<=0){e.g=2;s.pok++;p.hp=min(100,p.hp+3);DZ.huk();wstrzas(6);odlam(e.x,e.z,30,0,8,d);s.bl.push({x:e.x,z:e.z,r:210,c:RE,t:0,a:0,k:1});for(const q of s.wr)if(q!=e&&q.hp>0&&hypot(q.x-e.x,q.z+1-e.z)<1.9)trafienie(q,20,{w:1,lan:1,m:1,kb:4,d:sign(q.x-e.x)||1})}return}
  // tarcza zatrzymuje wszystko z przodu; otwierają ją podrzut, kop, finiszer i uderzenie z góry
  if(e.k=='tar'&&e.on&&!(e.otw>0)&&dm<900&&(o.d||sign(e.x-p.x)||1)*e.f<0){if(!(o.up||o.kop||o.m&&!o.w)){e.nt=.05;e.vx=-e.f*1.1;e.c.uderz(2);if(!o.w&&p.on)p.vx=-p.f*2.2;const x=e.x+e.f*.55,z=e.z+rr(.9,1.5);blysk(x,z,80,'#fff');odlam(x,z,7,'#fff',4);DZ.blok();s.stop=max(s.stop,.03);return}
    e.otw=2.6;e.cd=max(e.cd,1.2);dm*=.7;napis(e.x,e.z+2.3,'Tarcza otwarta',CJ);DZ.blok()}
  // Porządkowy potrafi zasłonić się przed lekkim ciosem; ciężki przełamuje zasłonę
  if(e.k=='por'&&e.on&&!o.m&&!o.up&&dm<60&&(e.a=='blok'||(e.a=='garda'||e.a=='idzie')&&random()<.3)&&(p.x-e.x)*e.f>0){gra(e,'blok');e.hp=max(1,e.hp-dm*.15);e.nt=.05;e.vx=-e.f*2.2;e.c.uderz(4);const x=e.x+e.f*.55;blysk(x,e.z+1.35,90,'#fff');odlam(x,e.z+1.35,9,'#fff',4);DZ.blok();s.cios++;s.ct=1.9;s.stop=max(s.stop,.05);return}
  // styl rośnie szybciej, gdy ciosy się nie powtarzają; ranga dodaje siły
  if(!o.lan&&dm<900){const m=p.a,n=s.ruchy.filter(q=>q==m).length;s.styl=min(100,s.styl+(o.m?9:4.5)*max(.25,1-.22*n));s.ruchy.push(m);if(s.ruchy.length>7)s.ruchy.shift();dm*=1+.06*ranga()}if(ma('glod')&&s.cios>=9)p.hp=min(100,p.hp+1.2);
  if(dm<900)dm*=1.08**ileMa('wzo');e.hp-=dm;e.biel=.05;e.c?.uderz((o.m?11:7)*(d0(e,o)*e.f<0?1:-1),o.bok||rr(-4,4));e.nt=.05;const z=e.z+e.T.h*rr(.5,.75),d=o.d||p.f;blysk(e.x-d*.2,z,o.m?118:74);odlam(e.x,z,o.m?26:12,0,o.m?7:4.5,d);s.cios++;s.ct=1.9;s.stop=max(s.stop,o.m?.1:.055);wstrzas(o.m?11:5);DZ.traf(o.m?1:.65);p.en=min(100,p.en+(o.w?0:5));
  if(e.a=='celuje')e.mierz=null;if(e.k=='lac')e.wyl=1.3;if(e.k=='plu'&&e.a=='pluj')e.o=1;const pancerny=e.T.sz&&!o.m||e.k=='trn'&&!(e.oglu>0)&&!o.m||e.a=='szarza';if(e.hp<=0){smierc(e,d,o);return}
  if(o.kop&&!e.T.sz){e.vz=3.4;e.on=0;e.vx=d*10.5;e.zaw=0;e.rzut=.6;gra(e,'lot');return}
  if(o.dol&&!e.T.sz&&!e.on){e.vz=-11;e.vx=d*2.5;e.zaw=0;gra(e,'lot')}else if(o.up&&e.T.k>.2){e.vz=o.up;e.on=0;e.vx=d*.7;e.zaw=.5;gra(e,'lot')}else if(!e.on&&!e.T.sz){e.vz=1.7;e.zaw=.55;e.vx=clamp((p.x+p.f*1.25-e.x)*3,-3,3);e.z=lerp(e.z,p.z+.15,.5);gra(e,'lot',.12)}else if(!pancerny&&!(e.T.t&&e.a=='cios'&&!e.tr&&!o.m&&random()<.55)){gra(e,'traf');e.vx=d*(o.kb||3)*e.T.k;e.cd=max(e.cd,.45)}}
function smierc(e,d,o){const s=stan;e.hp=0;e.al=1;e.gro=0;if(e.k=='plu')wybuch(e);if(e.k=='zar'&&s.pl.zn>0)uwolnij();e.vx=d*(o.m?7:4)*max(.35,e.T.k);e.vz=max(e.vz,o.m?4:2.4);e.on=0;gra(e,'pada');DZ.huk();odlam(e.x,e.z+1.1,34,0,7,d);s.bl.push({x:e.x,z:e.z+1.1,r:e.T.sz?420:210,c:CY,t:0,a:0,k:1});if(!s.wr.some(q=>q.hp>0)||e.T.sz&&!s.wr.some(q=>q!=e&&q.T.sz&&q.hp>0)){s.sl=.22;s.st=RM?0:.55;s.zt=1.2}
  if(e.mierz)e.mierz=null;if(e.T.sz&&!s.wr.some(q=>q!=e&&q.T.sz&&q.hp>0)){for(const q of s.wr)if(q.hp>0&&q!=e)trafienie(q,999,{d:sign(q.x-e.x)||1,m:1});}s.pok++;s.pl.hp=min(100,s.pl.hp+(e.T.t?7:4))}
function boli(e,dm){const s=stan,p=s.pl;if(s.grom)return;if(p.uni>0&&p.hp>0&&!p.cf&&ma('refleks')){p.cf=1;s.zw=1.7;p.en=min(100,p.en+35);napis(p.x,p.z+2.4,'Zimny refleks',CJ);s.bl.push({x:p.x,z:p.z+1,r:300,c:CY,t:0,a:0,k:1})}if(p.inv>0||p.hp<=0)return;dm*=MOC();if(p.zn>0){p.hp=max(1,p.hp-dm*.4);p.biel=.05;p.inv=.4;DZ.boli();return}if(ma('skora'))dm*=.67;dm*=.95**ileMa('wzr');const przod=(e.x-p.x)*p.f>-.3;
  if(p.blk&&przod){if(p.garda<.2){DZ.blok();s.stop=.09;s.sl=.35;s.st=.35;blysk(p.x+p.f*.6,p.z+1.35,170,'#fff');odlam(p.x+p.f*.6,p.z+1.35,22,CJ,6);p.en=min(100,p.en+22);p.inv=.35;napis(p.x,p.z+2.4,'Idealny blok',CJ);if(e.poc)odbij(e.poc);else if(!e.T.sz){gra(e,'traf');e.cd=1.3;e.vx=-sign(p.x-e.x)*4}else{e.cd=1.6;gra(e,'traf');e.t=-.5}p.c?.uderz(3);p.kontra=.8;if(ma('lustro')&&!e.poc){s.wi.push({x0:p.x+p.f*.5,x1:e.x,z:p.z+1.35,z1:e.z+1.3,w:.5,t:0});trafienie(e,35,{w:1,kb:4,d:sign(e.x-p.x)||p.f})}}
    else{DZ.blok();p.c?.uderz(5);p.hp-=dm*.12;p.vx=-p.f*3.4;odlam(p.x+p.f*.6,p.z+1.35,8,'#fff',4);wstrzas(4);s.stop=.04}return}
  p.hp=max(0,p.hp-dm);p.biel=.05;p.mig=.75;p.c?.uderz((8+dm*.2)*((e.x-p.x)*p.f>0?1:-1),rr(-3,3));p.inv=.75;p.vx=sign(p.x-e.x)*(4+dm*.12);p.vz=p.on?0:3;blysk(p.x,p.z+1.2,130,RE);odlam(p.x,p.z+1.2,14,RE,5);DZ.boli();wstrzas(10);s.stop=.08;s.cios=0;s.styl*=.5;gra(p,p.hp<=0?'pada':'traf');if(p.hp<=0){s.sl=.4;s.st=1;setTimeout(()=>{if(stan==s)panel('Upadłeś na mokry asfalt','Oni już wiedzą, że się budzisz. Spróbuj jeszcze raz.','Od ostatniej fali')},1300)}}
function krokB(dt){const s=stan,p=s.pl,k0=KIE();if(s.grom){bohaterGrom(dt);return}if(p.zn>0){p.t+=dt;p.inv-=dt;p.biel-=dt;p.mig-=dt;p.uni=0;p.lufy=null;p.przodem=0;p.blk=0;p.patrz=.5;p.c.ost*=.01**dt;ozyw(p,dt);return}p.t+=dt;p.inv-=dt;p.biel-=dt;p.mig-=dt;p.cbt-=dt;p.uni-=dt;p.kontra=(p.kontra||0)-dt;p.en=min(100,p.en+dt*5*(1+.12*ileMa('wze')));if(p.buf&&p.a!='slizg'&&(p.bt-=dt)<0)p.buf=null;if(p.buf&&wykonaj(p.buf))p.buf=null;
  const at=ATAK[p.a],vx0=p.vx;let f=p.t;p.zaw=(p.zaw||0)-dt;
  if(at){
    if(p.a=='doskok'&&f<.3&&!p.tr){const e=s.wr.filter(e=>e.hp>0&&(e.x-p.x)*p.f>0&&abs(e.z-p.z)<1.4).sort((a,b)=>abs(a.x-p.x)-abs(b.x-p.x))[0],od=e?abs(e.x-p.x):9;if(f<.03)p.dos=0;if(f>.08){p.dos+=dt;if(od<2.5||p.dos>.3)p.dos=9;p.vx=od<1.35?p.f:p.f*(p.dos>1?11:17);if(f>.19&&p.dos<1)f=p.t=.19}}
    if(at.h[p.tr|0]<=f){const nr=p.tr=(p.tr|0)+1,ost=nr==at.h.length,zs=ma('dlugie')?1.25:1,sila=(at.m&&ma('finisz')?1.5:1)*(at.p&&ma('skok3')?1.3:1);let n=0;if(p.a=='doskok')p.vx=p.f*3;if(nr>1)DZ.ciach();
      for(const q of s.po)if(!q.od&&!q.fala&&(q.x-p.x)*p.f>-.4&&(q.x-p.x)*p.f<at.r*zs+.5&&abs(q.z-p.z-1)<1.2)odbij(q);
      if(p.egz){const e=p.egz;p.egz=null;if(e.hp>0){s.stop=.13;trafienie(e,999,{m:1});n++}}
      else for(const e of s.wr){const dx=(e.x-p.x)*p.f;if(e.hp>0&&dx>(at.w?-at.r-.4:-.45)*zs&&dx<at.r*zs+(e.T.sz?.45:0)&&abs(e.z+.2-p.z)<1.6){trafienie(e,at.d*sila*(p.kontra>0?1.8:1),{m:at.m&&ost||p.kontra>0,kop:at.kop,up:at.up,kb:at.m?7:nr<at.h.length?.6:2.4,dol:at.dol,bok:at.b?(nr%2?1:-1)*at.b:0,d:sign(e.x-p.x)||p.f});n++;
        if(ma('lancuch')&&++s.lz%3==0)s.wr.filter(q=>q!=e&&q.hp>0&&abs(q.x-e.x)<5).sort((a,b)=>abs(a.x-e.x)-abs(b.x-e.x)).slice(0,2).forEach(q=>{s.wi.push({x0:e.x,x1:q.x,z:e.z+1.2,z1:q.z+1.3,w:.45,t:0,zyg:1});trafienie(q,13,{w:1,lan:1,kb:1.5,d:sign(q.x-e.x)||p.f})})}}
      if(n&&!p.on){p.vz=max(p.vz,1.7);p.zaw=.5}if(n&&at.m){s.stop=max(s.stop,.12);if(!RM&&s.st<=0){s.st=.17;s.sl=.4;s.zt=1.12}}
      if(at.up&&K.u&&p.on){p.on=0;p.vz=7.7;p.skoki=1;p.sz=0;p.zaw=0;gra(p,'wznos');for(const e of s.wr)if(!e.on&&e.vz>5){e.zaw=.75}}}
    if(p.a in ATAK&&kon(p)){if(p.po&&p.a=='seria'){p.po=0;p.igl=0;namierz(p,KIE());gra(p,'promien')}else gra(p,p.on?'garda':'spada')}}
  else if(p.a=='promien'){lufy(p);if(p.on)p.vx*=.0004**dt;if(f>=(p.dwa?.2:.17)&&!p.tr){p.tr=1;p.zam=[null,null];DZ.wiazka();wstrzas(p.dwa?9:7);
      if(p.igl){const w=p.c.wylot(p.f>0?1:0);for(const[a,b]of[[.9,.8],[2.2,1],[3.8,1.2]]){const x=p.x+p.f*a,y=pod(x,p.z);s.wi.push({x0:w.x,x1:x,z:w.z,z1:y+.05,w:.55,t:0});s.bl.push({x,z:y+.1,r:150,c:CY,t:0,a:0,k:1});odlam(x,.2,8,CJ,5);for(const e of s.wr)if(e.hp>0&&abs(e.x-x)<b)trafienie(e,17,{w:1,up:e.T.sz?0:4.6,d:p.f})}p.zaw=.4;p.zam[p.f>0?1:0]=[p.f*.78,-.62]}
      else if(p.dwa){pal(0);pal(1)}else pal(p.f>0?1:0);
      p.c.uderz(p.dwa?1:-3);if(!p.dwa)p.vx=-p.f*(p.on?1.1:2.4)}if(kon(p)){p.igl=0;gra(p,p.on?'garda':'spada')}}
  else if((p.a=='traf'||p.a=='lad'||p.a=='laduj')&&kon(p))gra(p,'stoi');
  if(p.a!='promien'){p.lufy=null;p.przodem=0}
  const zajety=p.zn>0||WALKA(p)||p.a=='traf'||p.hp<=0||p.uni>0;p.blk=K.b&&!k0&&p.on&&!zajety?1:0;p.garda=p.blk?p.garda+dt:0;
  if(p.blk){if(p.a!='blok')gra(p,'blok');p.vx*=.0001**dt;cel(p)}else if(p.a=='blok')gra(p,'garda');
  if(p.a=='zwrot'&&p.on&&!zajety){p.vx*=.0004**dt;if(kon(p)||!k0){p.f=k0||p.f;p.vx=k0*2.4;gra(p,k0?'bieg':'garda')}}else if(!zajety&&!p.blk){const w=K.s&&p.on,v=k0*(w?1.35:4.95*(K.an||1));if(p.on&&k0&&p.vx*k0<-3.2&&p.a!='lad'){gra(p,'zwrot')}else{p.vx=lerp(p.vx,v,1-(p.on?(k0?(w?1e-3:3e-5):p.a=='hamuje'?.02:2e-4):.004)**dt);if(k0)p.f=k0}}else if(p.uni<=0)p.vx*=(p.on?.002:.2)**dt;
  if(!p.on){if(p.a=='szus'&&p.uni>0)p.vz=0;else if(p.a=='zrzut'){if(p.gil&&p.t<.3)p.vz-=15*dt;else{p.vz=p.t<.15?1.2:-21;p.vx*=.02**dt}}else p.vz-=(p.zaw>0&&p.vz<1.7?4.2:at?.p?10:19.5)*dt}const z0=p.z;p.x=clamp(p.x+p.vx*dt,LEWO(),s.wyjscie?90:61.5);p.z+=p.vz*dt;
  const gr=pod(p.x,z0);if(p.on){if(K.d&&p.z>.1&&p.buf==null&&K.dn){K.dn=0;p.on=0;p.z-=.06;p.vz=-1;gra(p,'spada')}else if(p.z>gr+.03){p.on=0;p.skoki=1;if(!zajety)gra(p,'spada')}else{p.z=gr;p.vz=0}}
  else if(p.vz<=0&&p.z<=gr){p.z=gr;p.on=1;p.skoki=0;if(p.a=='zrzut'){DZ.huk();wstrzas(14);s.stop=.07;s.bl.push({x:p.x,z:p.z+.15,r:330*(p.gil?1.2:1)*(ma('grom')?1.8:1),c:CY,t:0,a:0,k:1});odlam(p.x,p.z+.2,p.gil?44:30,0,p.gil?9:7);const zas=(p.gil?2.7:2.3)*(ma('grom')?2:1),mc=(p.gil?38:26)*(p.gil&&ma('finisz')?1.5:1)*(ma('skok3')?1.3:1);for(const e of s.wr)if(e.hp>0&&abs(e.x-p.x)<zas&&abs(e.z-p.z)<1.4)trafienie(e,mc,{m:1,d:sign(e.x-p.x)||p.f,up:e.T.sz?0:5.2});gra(p,'laduj');p.vx=0}else if(p.hp>0){DZ.lad();if(!WALKA(p)&&p.a!='traf')gra(p,'lad');for(let i=0;i<5;i++)s.cz.push({x:p.x+rr(-.3,.3),z:p.z,vx:rr(-2,2),vz:rr(1,2.5),r:rr(2,4),a:0,w:9,t:0,l:.35,c:'#fff'})}p.vz=0}
  if(!zajety&&!p.blk&&p.hp>0){if(p.on){if(p.a=='lad'&&!k0){}else if(p.a=='zwrot'||p.a=='laduj'&&!k0){}else if(p.a=='uklon'&&!k0&&!kon(p)){if(p.t>1.2&&!p.tr){p.tr=1;p.en=min(100,p.en+30)}}else if(k0&&K.s){if(p.a!='kroczy')gra(p,'kroczy');p.t+=dt*(clamp(abs(p.vx)/1.0,.6,1.6)-1)}else if(abs(p.vx)>1.1&&k0){if(p.a!='bieg')gra(p,'bieg');p.t+=dt*(clamp(abs(p.vx)/3.8,.55,1.55)-1);const i=floor(p.t/dl('bieg')*2+.3);if(p.ki!=i)DZ.krok();p.ki=i}else if(p.a=='bieg'&&abs(p.vx)>3.2)gra(p,'hamuje');else if(p.a=='hamuje'&&!kon(p)&&abs(p.vx)>.25){}else{const w=p.bj>0?'garda':'stoi';if(p.a!=w)gra(p,w)}}else if((p.a!='salto'&&p.a!='wznos'&&p.a!='skok2'&&p.a!='szus')||kon(p)){if(p.vz>1.5){if(p.a!='wgore')gra(p,'wgore')}else if(p.a!='spada')gra(p,'spada')}}
  else if(p.uni<=0&&p.a=='slizg')gra(p,'stoi');
  // garda tylko w walce: po własnym ciosie, bloku, trafieniu albo gdy ktoś obok bierze zamach; poza tym stoi luźno
  if(WALKA(p)||p.a=='blok'||p.a=='traf'||s.wr.some(e=>e.hp>0&&e.a=='cios'&&abs(e.x-p.x)<e.T.rg+1.6))p.bj=1.5;else p.bj=max(0,(p.bj||0)-dt);
  // patrzy na najbliższego wroga, a w postawie sam się do niego obraca
  {let b=null;for(const e of s.wr)if(e.hp>0&&abs(e.x-p.x)<9&&(!b||abs(e.x-p.x)<abs(b.x-p.x)))b=e;if(b&&p.a=='garda'&&!k0)p.f=sign(b.x-p.x)||p.f;const pr=b&&(b.x-p.x)*p.f>.3&&p.a!='slizg'&&p.a!='salto'&&p.a!='mlyn'&&p.a!='uklon';p.patrz=pr?clamp(atan2(b.z-p.z,max(.8,abs(b.x-p.x))),-.12,.75)*.8:0}
  // ostrza: wysuwają się do walki, dłuższe w ciężkich ciosach; smuga idzie za prawdziwym końcem ostrza
  p.c.fv-=clamp((p.vx-vx0)*p.f,-1.2,1.2)*1.1;const walka=at||p.a=='zrzut'||p.a=='laduj'||p.a=='wznos'||p.a=='garda'||p.a=='blok'||p.a=='traf',duzy=at?.m||p.a=='zrzut'||p.a=='laduj'||p.a=='wyrzut';
  const oc=!walka?0:p.a=='garda'||p.a=='traf'?.34:1;p.c.ost+=clamp(oc-p.c.ost,-5*dt,14*dt);p.c.ky=at&&!at.p&&!at.up?.34:0;p.c.sk+=((duzy?1.42:1.08)*(ma('dlugie')?1.25:1)-p.c.sk)*(1-Math.exp(-dt*22));ozyw(p,dt);
  const on=at&&at.h.some(h=>f>h-.1&&f<h+.075)||p.a=='zrzut'||p.a=='laduj'&&p.t<.12||p.a=='wznos'&&p.t<.12;for(const i of[0,1]){let[a,b,c,d]=p.c.tip[i];if(at?.nog){if(i)break;const A=p.c.J[at.nog+1],B=p.c.J[at.nog-1];a=A[0]*1.12-B[0]*.12;b=A[2]*1.12-B[2]*.12;c=lerp(A[0],B[0],.55);d=lerp(A[2],B[2],.55)}if(on)s.sm[i].push({x:a,z:b,x2:lerp(a,c,.72),z2:lerp(b,d,.72),t:0})}}
const ozyw=(o,dt)=>{o.gr=pod(o.x,o.z+.05);const z=o.z;if(o.k=='zar'&&o.hp>0)o.z+=.24+.06*sin(stan.czas*2.2);o.c.krok(o,dt);o.z=z};
/* ---------- przeciwnicy ---------- */
function dodaj(k,x){const T=TYP[k];if(RADY[k]&&!RADY[k][1]){RADY[k][1]=1;stan.kol.push(RADY[k][0].replace('%U',PAD.on?'('+nazwaA('ciezki')+')':DOTYK?'(Podrzut)':'(U)'))}stan.wr.push({k,T,x,z:T.lata?rr(3,3.8):0,vx:0,vz:0,f:x>stan.pl.x?-1:1,on:1,a:'bieg',nr:1,y:.12+stan.wr.length*.1,al:1,c:T.lata?null:new Cialo(k),t:random(),hp:T.hp*(T.sz?(1+(MOC()-1)*.45)*(FALE[stan.fala-1]?.[2]||1):MOC()),cd:rr(.4,1.4),nt:0,biel:0,od:rr(.8,1.45)})}
/* dron: krąży nad głową, celuje, strzela wolnym pociskiem albo pikuje */
function krokD(e,dt){const s=stan,p=s.pl;e.t+=dt;e.nt-=dt;e.biel-=dt;if(e.hp<=0)return;e.ogl=(e.ogl||0)-dt;e.st??=random()*6;if(e.ogl>0){e.vx*=.05**dt;e.vz-=6*dt;e.x+=e.vx*dt;e.z=max(.5,e.z+e.vz*dt);e.a='ogl';return}
  const nr=s.wr.filter(q=>q.T.lata&&q.hp>0).indexOf(e),bok=e.bok??=random()<.5?-1:1,cx=clamp(p.x+bok*(2.7+nr*.9+.7*sin(e.t*.7+e.st)),LEWO(),62.5),cz=2.15+pod(cx,9)*.55+nr*.35+.16*sin(e.t*2.3+e.st);
  if(e.nur){e.nur-=dt;e.x+=e.vx*dt;e.z+=e.vz*dt;if(!e.ud&&hypot(e.x-p.x,e.z-p.z-1)<.75){e.ud=1;boli(e,e.T.dm*1.2)}if(e.z<.55){e.vz=abs(e.vz)*.7}if(e.nur<=0){e.nur=0;e.cd=e.T.cd*rr(.7,1.2);e.bok*=-1}return}
  const cel=e.cz>0?.25:1;e.vx=lerp(e.vx,clamp((cx-e.x)*2.4,-5,5)*cel+(s.wia||0)*.12,1-.02**dt);e.vz=lerp(e.vz,clamp((cz-e.z)*2.6,-4,4),1-.02**dt);e.x+=e.vx*dt;e.z+=e.vz*dt;e.f=sign(p.x-e.x)||e.f;e.cd-=dt;e.a='lot';
  if(e.cz>0){e.cz-=dt;if(floor(e.cz*9)!=e.pi){e.pi=floor(e.cz*9);DZ.mierzy()}if(e.cz<=0){if(e.ud2){e.ud=0;e.nur=.85;const a=atan2(p.z+.9-e.z,p.x-e.x);e.vx=cos(a)*8.5;e.vz=sin(a)*8.5;DZ.skok()}else{strzel(e,e.x+e.f*.3,e.z-.1,p.x,p.z+1,11,e.T.dm)}e.cd=e.T.cd*rr(.8,1.3)}}
  else if(e.cd<=0&&p.hp>0&&abs(e.x-p.x)<6&&s.wr.filter(q=>q.cz>0).length<2){e.cz=.75;e.ud2=random()<.35}}
/* ---------- zachowanie nowych frakcji ---------- */
const lacznikDla=e=>e.k=='lac'?null:stan.wr.find(q=>q.k=='lac'&&q.hp>0&&!(q.wyl>0)&&q.on&&abs(q.x-e.x)<5.2),oslona=e=>!!lacznikDla(e);
function uwolnij(sam){const s=stan,p=s.pl;p.zn=0;p.inv=max(p.inv,.7);p.vz=2;p.on=0;gra(p,'spada');s.bl.push({x:p.x,z:p.z+1,r:320,c:CY,t:0,a:0,k:1});DZ.huk();if(sam){napis(p.x,p.z+2.5,'Wolny!',CJ);const w=p.znk;if(w&&w.hp>0){trafienie(w,26,{w:1,m:1,d:sign(w.x-p.x)||1});w.cd=2.2}}}
/* pęcherze Plujki pękają także po jej śmierci: ranią wszystkich wokół */
function wybuch(e){const s=stan,p=s.pl;s.kal.push({x:e.x,z:pod(e.x,e.z+.1),r:1.15,t:0});s.bl.push({x:e.x,z:e.z+.9,r:260,c:RE,t:0,a:0,k:1});odlam(e.x,e.z+1,26,RE,7);for(const q of s.wr)if(q!=e&&q.hp>0&&hypot(q.x-e.x,q.z-e.z)<1.9)trafienie(q,24,{w:1,lan:1,m:1,kb:5,d:sign(q.x-e.x)||1});if(hypot(p.x-e.x,p.z-e.z)<1.3&&p.uni<=0)boli({x:e.x,z:e.z,T:{h:1,sz:1},hp:0},8)}
const pierscien=(e,x,z,r)=>{stan.psi.push({x,z,r:.2,mx:r,t:0,wl:e});DZ.psi();wstrzas(5)};
const NOWE={
  cien(e,dt,dx,ad,p){   // znika w smudze dymu, wraca za plecami i od razu tnie
    if(e.a=='znika'){e.cz+=dt;e.vx*=.001**dt;e.nt=.05;const c=e.cz;if(c<.28)e.al=max(.02,1-c/.24);else if(!e.o){e.o=1;const g=p.x-p.f*1.2;e.x=clamp(g,LEWO(),62.5);e.z=pod(e.x,p.z+.1)<=p.z+.05&&p.on?pod(e.x,p.z+.1):0;e.on=1;e.c.pas=null;e.f=sign(p.x-e.x)||1;odlam(e.x,e.z+1,16,'#111',3);DZ.cien()}else if(c>.52){e.al=min(1,(c-.52)/.16);if(c>.7){e.al=1;e.nt=0;atakuj(e,random()<.5?'o1':'o2');e.t=.12}}return 1}
    if(e.z>.05&&!/cios|odskok/.test(e.a)){e.on=0;e.vz=0;gra(e,'lot');return 1}
    if(e.oc<0&&e.cd<=0&&ad>1.1&&ad<9&&p.hp>0&&!(p.zn>0)&&random()<dt*1.5&&/garda|idzie|stoi|bieg/.test(e.a)){gra(e,'znika');e.cz=0;e.o=0;odlam(e.x,e.z+1,18,'#111',3);DZ.cien();e.cd=2.4;return 1}},
  lac(e,dt,dx,ad,p){   // trzyma dystans i podtrzymuje osłonę sojuszników
    e.wyl=(e.wyl||0)-dt;if(ad<2.1&&e.ucd<=0&&/garda|idzie|stoi/.test(e.a)&&stan.wr.some(q=>q!=e&&q.hp>0)){odskocz(e,dx);return 1}},
  trn(e,dt,dx,ad,p){const s=stan;e.oglu=(e.oglu||0)-dt;
    if(e.a=='szarza'){e.cz+=dt;if(e.cz<.62){e.t=0;e.vx=-e.f*.7;e.gro=1;if(floor(e.cz*9)!=e.pi){e.pi=floor(e.cz*9);DZ.mierzy();s.cz.push({x:e.x-e.f*.5,z:.1,vx:-e.f*rr(2,4),vz:rr(1,3),r:rr(4,8),a:0,w:6,t:0,l:.5,c:'#fff'})}}
      else{e.gro=0;e.vx=e.f*min(11.5,(e.cz-.62)*34);wstrzas(2);if(floor(e.cz*7)!=e.pi){e.pi=floor(e.cz*7);DZ.lad()}
        if(!e.ud&&abs(dx)<1&&p.z<1.5&&p.uni<=0&&p.hp>0){e.ud=1;const bl=p.blk&&p.garda<.2;boli(e,e.T.dm*1.35);if(bl){e.oglu=2.2;gra(e,'traf');e.vx=-e.f*3;return 1}p.vx=e.f*9;p.vz=3.4;p.on=0}
        for(const q of s.wr)if(q!=e&&q.hp>0&&!q.T.lata&&abs(q.x-e.x)<.9&&q.on)trafienie(q,22,{w:1,lan:1,m:1,kb:7,up:4,d:e.f});
        if(e.cz>.62&&((p.x-e.x)*e.f<-3.2||e.cz>2||e.x<LEWO()+.1||e.x>62)){e.oglu=1.7;gra(e,'traf');e.t=-1.1;e.cd=e.T.cd*rr(.9,1.4);napis(e.x,e.z+2.6,'Odsłonięty',CJ)}}
      e.x=clamp(e.x+e.vx*dt,LEWO(),62.6);return 1}
    if(e.oc<0&&e.cd<=0&&ad>2.6&&ad<9.5&&p.z<1.6&&/garda|idzie|bieg/.test(e.a)&&random()<dt*2.4&&abs(X(e.x)-W/2)<W/2-20){gra(e,'szarza');e.f=sign(dx)||e.f;e.cz=0;e.ud=0;return 1}},
  szp(e,dt,dx,ad,p){   // skok z daleka zakończony serią cięć
    if(e.a=='salto'){const T=.72,u=min(1,e.t/T);e.sus=1;e.x=clamp(lerp(e.sx0,e.sx1,u),LEWO()-.4,63);e.z=8.6*u*(1-u);if(u>=1){e.z=0;e.sus=0;e.f=sign(p.x-e.x)||e.f;DZ.lad();wstrzas(6);for(let i=0;i<7;i++)stan.cz.push({x:e.x+rr(-.4,.4),z:.05,vx:rr(-3,3),vz:rr(1,3),r:rr(3,6),a:0,w:9,t:0,l:.4,c:'#fff'});if(abs(p.x-e.x)<.95&&p.z<1&&p.uni<=0)boli(e,e.T.dm*1.2);atakuj(e,random()<.5?'t3':'t1')}return 1}
    if(e.oc<0&&e.cd<=0&&ad>2.4&&ad<7.5&&p.z<1.4&&/garda|idzie|bieg/.test(e.a)&&random()<dt*2.8){gra(e,'salto');e.sx0=e.x;e.sx1=p.x+p.vx*.3-sign(dx)*.35;DZ.ryk();return 1}},
  plu(e,dt,dx,ad,p){const s=stan;
    if(e.a=='pluj'){e.vx*=.001**dt;e.x+=e.vx*dt;e.gro=e.t<.46;if(e.t<.4)e.f=sign(dx)||e.f;if(!e.o&&e.t>.5){e.o=1;const x=e.x+e.f*.5,h=1.35,T=clamp(ad/8,.42,.95);DZ.plucie();for(const k of e.hp<e.T.hp*.5?[-.9,0,.9]:[0])s.po.push({x,z:h,vx:(p.x+p.vx*.25+k-x)/T,vz:(p.z+.3-h+.5*13*T*T)/T,t:0,wl:e,dm:e.T.dm,kw:1})}if(kon(e)){e.gro=0;gra(e,'garda');e.cd=e.T.cd*rr(.8,1.3)}return 1}
    if(e.oc<0&&e.cd<=0&&ad>1.7&&ad<8.5&&p.hp>0&&/garda|idzie|stoi/.test(e.a)&&abs(X(e.x)-W/2)<W/2-10){gra(e,'pluj');e.o=0;return 1}},
  cen(e,dt,dx,ad,p){   // uderza laską w ziemię i wysyła pierścień, który odwraca kierunki
    if(e.a=='czar'){e.vx*=.001**dt;e.gro=e.t<.7;if(e.t<.6)e.f=sign(dx)||e.f;if(!e.o&&e.t>.72){e.o=1;const J=e.c.J[12];pierscien(e,J[0]+e.f*.5,J[2]+.1,6.2)}if(kon(e)){e.gro=0;gra(e,'garda');e.cd=e.T.cd*rr(.9,1.4)}return 1}
    if(e.oc<0&&e.cd<=0&&ad>1.4&&ad<6&&p.hp>0&&!(p.odw>0)&&/garda|idzie|stoi/.test(e.a)&&stan.wr.filter(q=>q.a=='czar').length<1&&random()<dt*2){gra(e,'czar');e.o=0;DZ.laduje();return 1}},
  zar(e,dt,dx,ad,p){const s=stan,polowa=e.hp<e.T.hp*.5;e.f=sign(dx)||e.f;e.mcd=(e.mcd??3)-dt;
    if(e.a=='traf'){if(kon(e))gra(e,'garda');e.czaruje=0;e.gro=0;e.vx*=.01**dt;e.x=clamp(e.x+e.vx*dt,LEWO(),62.5);return 1}
    if(e.a=='czar'){e.vx*=.02**dt;const C=[p.x,p.z+1.15];e.czaruje=1;if(e.t<.62){e.gro=1;const u=1-.0006**dt;e.mierz=e.mierz?[lerp(e.mierz[0],C[0],u),lerp(e.mierz[1],C[1],u)]:C;if(floor(e.t*9)!=e.pi){e.pi=floor(e.t*9);DZ.mierzy()}}
      else if(!e.o&&e.t>.76){e.o=1;e.gro=0;const J=e.c.J[12],a=atan2(e.mierz[1]-J[2],e.mierz[0]-J[0]);
        if(e.co=='chwyt'){s.wi.push({x0:J[0],z:J[2],x1:J[0]+cos(a)*14,z1:J[2]+sin(a)*14,w:.8,t:0,zyg:1,c:RE});DZ.psi();const ox=p.x-J[0],oz=p.z+1-J[2],t=ox*cos(a)+oz*sin(a),od=abs(ox*sin(a)-oz*cos(a));
          if(t>0&&t<14&&od<.62&&p.hp>0){if(p.uni>0||p.inv>0){}else if(p.blk){DZ.blok();p.en=max(0,p.en-25);napis(p.x,p.z+2.4,'Odparte',CJ);p.vx=-p.f*4}else{p.zn=polowa?2.9:2.4;p.zn0=p.zn;p.znk=e;p.vx=p.vz=0;p.on=0;p.buf=null;gra(p,'zniew');DZ.boli();s.stop=.08;for(const q in K)if(q!='l'&&q!='p')K[q]=0}}}
        else if(e.co=='pierscien')pierscien(e,J[0],J[2],7.5);
        else for(const q of[-1,1]){const x=clamp(e.x+q*rr(1.4,2.4),LEWO(),62.4);dodaj(q<0?'org':polowa?'gon':'org',x);const m=s.wr[s.wr.length-1];m.mar=e;m.hp=m.T.hp*.55;m.x=x;m.oc=-1;gra(m,'wstaje');s.bl.push({x,z:.3,r:150,c:RE,t:0,a:0,k:1})}}
      if(kon(e)){e.czaruje=0;e.mierz=null;gra(e,'garda');e.cd=e.T.cd*(polowa?.7:1)*rr(.8,1.3)}e.x=clamp(e.x+e.vx*dt,LEWO(),62.5);return 1}
    if(p.zn>0&&p.znk==e){e.czaruje=1;e.mierz=[p.x,p.z+1.1];e.vx*=.01**dt;return 1}e.czaruje=0;
    if(ad<1.7&&e.ucd<=0){e.ucd=rr(1.6,2.6);e.nt=.35;e.vx=-e.f*13;gra(e,'odskok');DZ.skok();return 1}
    if(e.a=='odskok'){e.vx*=.03**dt;e.x=clamp(e.x+e.vx*dt,LEWO(),62.5);if(kon(e))gra(e,'garda');return 1}
    if(e.cd<=0&&p.hp>0&&ad<11){const mar=s.wr.filter(q=>q.mar&&q.hp>0).length;e.co=mar<1&&e.mcd<=0?'marionetki':random()<.58?'chwyt':'pierscien';if(e.co=='marionetki')e.mcd=polowa?9:13;e.o=0;e.mierz=null;gra(e,'czar');DZ.laduje();return 1}
    const v=ad>5.2?1:ad<3.6?-.9:0;e.vx=lerp(e.vx,v*e.f*(ad>8?e.T.vb:e.T.v),1-.03**dt);if(e.a!='garda')gra(e,'garda');e.x=clamp(e.x+e.vx*dt,LEWO(),62.5);return 1}};
/* kałuże, pierścienie i uchwyt Zarządcy */
function krokF(dt){const s=stan,p=s.pl;p.odw=(p.odw||0)-dt;
  for(const k of s.kal){k.t+=dt;if(k.t>.25&&p.on&&p.hp>0&&p.uni<=0&&abs(p.x-k.x)<k.r&&abs(p.z-k.z)<.12&&(k.dz=(k.dz||0)-dt)<=0){k.dz=.45;p.hp=max(1,p.hp-3.2*MOC()*(ma('skora')?.67:1));p.biel=.04;p.c.uderz(2);odlam(p.x,p.z+.2,7,RE,3);DZ.syk()}}s.kal=s.kal.filter(k=>k.t<5.5);
  for(const q of s.psi){q.t+=dt;q.r+=dt*7.4;if(!q.kon&&p.hp>0&&abs(hypot(p.x-q.x,p.z+1-q.z)-q.r)<.4){q.kon=1;if(p.uni>0||p.inv>0){}else if(p.blk){DZ.blok();napis(p.x,p.z+2.4,'Odparte',CJ);p.en=max(0,p.en-12)}else{p.odw=2.8;p.en=max(0,p.en-20);p.c.uderz(6,4);napis(p.x,p.z+2.5,'Kierunki odwrócone',RE);DZ.boli();s.styl*=.7}}}s.psi=s.psi.filter(q=>q.r<q.mx);
  if(p.zn>0){p.zn-=dt*.55;p.hp=max(1,p.hp-dt*5*MOC());p.en=max(0,p.en-dt*14);p.vx=p.vz=0;const w=p.znk;p.x=clamp(p.x+(w&&w.hp>0?sign(w.x-p.x)*.35*dt:0),LEWO(),61.5);p.z=lerp(p.z,pod(p.x,p.z)+.62+.05*sin(s.czas*17),1-.02**dt);p.on=0;if(!w||w.hp<=0)uwolnij();else if(p.zn<=0){uwolnij();boli({x:w.x,z:p.z,T:{h:1,sz:1},hp:0},12)}}}
function strzel(e,x,z,cx,cz,v,dm){const s=stan,a=atan2(cz-z,cx-x);s.po.push({x,z,vx:cos(a)*v,vz:sin(a)*v,t:0,wl:e,dm});blysk(x,z,60,RE);DZ.strzal()}
function krokP(dt){const s=stan,p=s.pl;for(const q of s.po){q.t+=dt;if(q.kw&&!q.od)q.vz-=13*dt;q.x+=q.vx*dt;q.z+=q.vz*dt;if(q.kw&&!q.od){const h=pod(q.x,q.z+.15);if(q.vz<0&&q.z<=h+.05){q.kon=2;s.kal.push({x:q.x,z:h,r:.72,t:0});odlam(q.x,h+.1,12,RE,4);DZ.syk();continue}}if(q.fala){q.r=min(1,q.t*5);if(!q.kon&&abs(q.x-p.x)<.5&&p.z<.85){q.kon=1;if(p.uni<=0){boli({x:q.x-sign(q.vx),z:0,T:{h:1},cd:0,poc:0,hp:0},q.dm)}}if(q.t>1.6)q.kon=2;continue}
    if(q.od){for(const e of s.wr)if(e.hp>0&&abs(e.x-q.x)<.55&&q.z>e.z-.35&&q.z<e.z+e.T.h+.1){trafienie(e,46,{w:1,m:1,kb:6,d:sign(q.vx)||1});q.kon=2;break}}
    else if(abs(q.x-p.x)<.38&&q.z>p.z+.05&&q.z<p.z+(p.a=='slizg'?.75:1.85)&&p.hp>0){const h=p.hp;boli({x:q.x-sign(q.vx)*.6,z:q.z,T:{h:1},poc:q},q.dm);if(!q.od&&p.uni<=0)q.kon=2}
    if(q.z<.02||q.t>2.2){q.kon=2;if(q.z<.1)odlam(q.x,.05,6,RE,3)}}s.po=s.po.filter(q=>q.kon!=2)}
function krokW(e,dt){if(e.T.lata){krokD(e,dt);return}if(e.al<1&&e.a!='znika')e.al=1;if(e.osl>0)e.osl-=dt;if(e.gro&&!/czar|szarza|pluj/.test(e.a))e.gro=0;if(e.mar&&e.mar.hp<=0&&e.hp>0){trafienie(e,999,{m:1,d:-e.f});return}const s=stan,p=s.pl;e.t+=dt;e.otw=(e.otw||0)-dt;ozyw(e,dt);e.nt-=dt;e.biel-=dt;e.cd-=dt;e.ucd=(e.ucd||0)-dt;const dx=p.x-e.x,ad=abs(dx),w0=e.a=='garda'||e.a=='idzie'||e.a=='stoi'||e.a=='bieg';
  e.patrz=e.hp>0&&e.on&&p.hp>0&&dx*e.f>.2?clamp(atan2(p.z-e.z,max(.8,ad)),-.12,.75)*.8:0;
  if(e.hp<=0){e.vz-=19*dt;e.x+=e.vx*dt;e.z+=e.vz*dt;if(e.z<=0){e.z=0;if(e.vz<-2){DZ.lad();wstrzas(e.T.sz?16:4)}e.vz=0;e.vx*=.01**dt;e.g=(e.g||0)+dt}return}
  if((e.rzut=(e.rzut||0)-dt)>0)for(const q of s.wr)if(q!=e&&q.hp>0&&abs(q.x-e.x)<.85&&abs(q.z-e.z)<1.7){trafienie(q,18,{w:1,m:1,kb:6,d:sign(e.vx)||1});e.rzut=0;e.vx*=.35;break}
  if(!e.on){e.sus=0;e.zaw=(e.zaw||0)-dt;e.vz-=(e.zaw>0&&e.vz<1.9?4.2:15)*dt;e.x+=e.vx*dt;e.z+=e.vz*dt;if(e.z<=0){e.z=0;e.on=1;e.vz=0;DZ.lad();gra(e,'wstaje');e.cd=.5}return}
  if(e.a=='wstaje'){e.vx*=.01**dt;e.x+=e.vx*dt;if(kon(e))gra(e,'garda');return}
  // odskok w tył przed ciosem albo po własnym ataku
  if(e.a=='odskok'){const u=clamp((e.t-.07)/.27,0,1);e.z=.13*sin(PI*u);if(e.t>.34)e.vx*=.0005**dt;e.x=clamp(e.x+e.vx*dt,LEWO()-.4,63);if(kon(e)){e.z=0;gra(e,'garda');if(e.k=='org'&&random()<.55)e.cd=min(e.cd,.12)}return}
  const at=ATAK[p.a];if(w0&&(!e.T.sz||e.k=='dyr')&&at&&p.t<.12&&ad<2.5&&dx*p.f<0&&e.wid!=p.nr){e.wid=p.nr;if(e.ucd<=0&&random()<({org:.3,gon:.42,dyr:.4,cien:.45,szp:.25,trn:0}[e.k]??.1)){odskocz(e,dx);return}}
  // goniec: salto nad bohaterem i cięcie zaraz po wylądowaniu
  if(e.a=='salto'&&e.k!='szp'){e.nt=.05;const u=min(1,e.t/.62);e.x=clamp(lerp(e.sx0,e.sx1,u),LEWO()-.4,63);e.z=7*u*(1-u);if(u>=1){e.z=0;e.f=sign(p.x-e.x)||e.f;DZ.lad();atakuj(e,random()<.5?'c1':'c2')}return}
  if(e.a=='celuje'){e.vx*=.001**dt;e.x+=e.vx*dt;e.cz+=dt;const C=[p.x,p.z+(p.a=='slizg'?.5:1.15)];if(e.cz<.8){if(dx*e.f>0||e.cz<.3)e.f=sign(dx)||e.f;const u=1-.0004**dt;e.mierz=e.mierz?[lerp(e.mierz[0],C[0],u),lerp(e.mierz[1],C[1],u)]:C;if(floor(e.cz*7)!=e.pi){e.pi=floor(e.cz*7);DZ.mierzy()}}
    else if(e.k=='cyb'?(e.o|0)<3&&e.cz>.95+.17*(e.o|0):!e.o&&e.cz>1.02){e.o=(e.o|0)+1;const J=e.c.J[12],l=hypot(e.mierz[0]-J[0],e.mierz[1]-J[2])||1,a=(e.mierz[0]-J[0])/l,b=(e.mierz[1]-J[2])/l;strzel(e,J[0]+a*(e.k=='cyb'?.4:.6),J[2]+b*(e.k=='cyb'?.4:.6),J[0]+a*9,J[2]+b*9,23,e.T.dm);e.c.uderz(5)}if(e.cz>(e.k=='cyb'?1.6:1.35)){e.mierz=null;gra(e,'garda');e.cd=e.T.cd*rr(.8,1.3)}return}
  if(NOWE[e.k]&&NOWE[e.k](e,dt,dx,ad,p))return;
  if(e.a=='traf'){if(kon(e))gra(e,'garda')}
  else if(e.a=='blok'){e.vx*=.004**dt;if(e.t>.42){gra(e,'garda');e.cd=min(e.cd,.2)}}
  else if(e.a=='cios'){const f=e.t,C=CI[KLIP(e,e.k)],n=e.tr|0,ost=n>=C.t.length;if(f<.25||n&&!ost&&f<C.t[n]-.22&&f>C.t[n-1]+.1)e.f=sign(dx)||e.f;if(f>C.h0&&f<C.h1)e.t-=dt*(C.z||(e.T.sz?.62:.56));if(!e.o&&f>C.o){e.o=1;DZ.ostrz()}
    if(C.t.some((t,i)=>i>=n&&f>=t-(C.t[0]-C.l)&&f<t+.03))e.vx=e.f*C.v*(ad<1.05?.15:1);else e.vx*=.0008**dt;
    if(!ost&&f>=C.t[n]){e.tr=n+1;DZ.ciach();if(e.fal){e.fal=0;s.po.push({x:e.x+e.f*.9,z:0,vx:e.f*8.5,vz:0,t:0,wl:e,dm:13,fala:1});DZ.huk();wstrzas(6)}const r=dx*e.f,ml=e.kc=='mlot'||e.T.sz&&!e.kc;if(e.kc=='seria'){e.f=sign(dx)||e.f}if(ml){wstrzas(13);DZ.huk();s.bl.push({x:e.x+e.f*1.9,z:.1,r:240,c:RE,t:0,a:0,k:1});odlam(e.x+e.f*1.9,.1,20,'#fff',6)}if(r>-.4&&r<e.T.rg+(ml?.25:.35)&&p.z-e.z<(ml?1.5:e.T.sz||e.kc=='o3'?.95:1.35)&&e.z-p.z<1.2)boli(e,e.T.dm*(n?.7:1))}
    if(kon(e)){gra(e,'garda');e.cd=e.T.cd*rr(.7,1.3)*(e.T.sz&&e.hp<e.T.hp*.5?.5:1);if(e.k=='org'&&ad<2&&random()<.5)odskocz(e,dx)}}
  else if(p.hp>0){if(e.k=='tar'&&dx*e.f<0){e.obr=(e.obr||0)+dt;if(e.obr>.6||e.otw>0&&e.obr>1.1){e.f=sign(dx);e.obr=0}}else{e.obr=0;e.f=sign(dx)||e.f}
    if((e.k=='str'||e.k=='cyb')&&!(e.oc>0)&&e.oc){const z=s.wr.filter(q=>q.a=='celuje').length;if(ad<1.9&&e.ucd<=0){odskocz(e,dx);return}if(e.cd<=0&&ad>2.1&&ad<9.5&&z<2&&abs(X(e.x)-W/2)<W/2-20){gra(e,'celuje');e.cz=0;e.o=0;e.mierz=null;return}}
    if(e.k=='gon'&&e.oc<0&&e.cd<=0&&ad>1.5&&ad<4.6&&p.z<1&&random()<dt*2.6){gra(e,'salto');e.sx0=e.x;e.sx1=p.x+sign(dx)*1.3;DZ.skok();return}
    if(e.k=='dyr'){const f=e.hp<e.T.hp*.33?2:e.hp<e.T.hp*.66?1:0;if(f>(e.faza||0)){e.faza=f;napis(e.x,e.z+2.4,'Da capo!',RE);for(const q of[-1,1])dodaj('dron',clamp(e.x+q*3,LEWO(),62))}if(e.cd<=0&&ad>3.4&&ad<9&&p.on&&random()<dt*2.2){atakuj(e,'o2');e.fal=1;return}}
    const zywi=s.wr.filter(q=>q.hp>0&&!q.T.lata),n=zywi.filter(q=>q.a=='cios').length,miejsce=zywi.filter(q=>q!=e&&abs(q.x-p.x)<ad).length,czeka=miejsce>=2&&e.hp>=e.T.hp&&!e.T.sz&&e.k!='str'&&e.k!='cyb'&&e.k!='szp';
    // po dobiegnięciu mierzy bohatera wzrokiem, stojąc luźno; dopiero potem przyjmuje gardę
    if(!e.oc&&ad<4.6)e.oc=e.hp<e.T.hp||ad<2.6?.01:rr(.35,.9);if(e.oc>0){e.oc-=dt;if(ad<2.4||e.hp<e.T.hp)e.oc=-1;if(e.oc<=0)e.oc=-1}
    const luz=!e.oc&&ad>4.6||e.oc>0||czeka&&ad>2.7,moze=!luz&&e.cd<=0&&n<(s.fala>2?2:1),cel=e.k=='str'||e.k=='cyb'?6+e.od:e.k=='lac'&&zywi.length>1?5.4+e.od:e.k=='plu'?4.6+e.od:e.k=='cen'?3.4+e.od:czeka?3.7+e.od*.5:moze?e.T.rg*.82:e.T.rg+e.od-.2+(e.prz||0);
    // praca nóg: krok w przód lub w tył, potem chwila w nieruchomej gardzie
    if((e.kr=(e.kr||0)-dt)<0){e.kr=rr(.9,2.1);e.prz=rr(-.55,.5)}
    if(moze&&p.z<1.6&&ad<e.T.rg*.95&&dx*e.f>0)atakuj(e,WYB[e.k][floor(random()*3)]);
    else if(moze&&(e.k=='org'||e.k=='dyr')&&p.z<1&&ad>1.9&&ad<3.5&&random()<dt*3.2)atakuj(e,'o3');
    else{const id=e.a=='idzie'||e.a=='bieg',lu=id?.06:.32;let v=e.oc>0?0:ad>cel+lu?1:ad<cel-lu-.06?-.85:0;for(const q of zywi)if(q!=e&&abs(q.x-e.x)<.8&&abs(q.x-p.x)<ad)v=min(v,ad<1.6?-.4:0);
      const bieg=ad>cel+2.2,t=v*e.f*(bieg?e.T.vb:e.T.v*(moze?1.35:1));e.vx=lerp(e.vx,t,1-(t?.0008:.00001)**dt);const u=abs(e.vx),w=u>3&&e.vx*e.f>0?'bieg':u>.35?'idzie':luz?'stoi':'garda';
      e.tz=(e.tz||0)-dt;if(e.a!=w&&(e.tz<=0||!w0)){gra(e,w);e.tz=.2}
      if(e.a=='idzie'||e.a=='bieg'){e.t+=dt*(clamp(e.vx*e.f/(e.a=='bieg'?3.78:2.14)/e.c.s,-1.4,1.6)-1);if(e.t<0)e.t+=dl(KLIP(e,e.k))}}}
  else if(e.a!='stoi'){e.vx*=.02**dt;if(abs(e.vx)<.4)gra(e,'stoi')}
  if(e.a=='traf'||p.hp<=0)e.vx*=.004**dt;e.x=clamp(e.x+e.vx*dt,LEWO()-.4,63)}
const odskocz=(e,dx)=>{e.mierz=null;e.f=sign(dx)||e.f;e.ucd=rr(1.8,3.2);e.nt=.3;e.vx=-e.f*(e.k=='por'||e.k=='tar'?4.6:6.4);gra(e,'odskok');DZ.skok()},atakuj=(e,k)=>{e.kc=k;gra(e,'cios');e.o=0;e.vx=0};
/* ---------- krok świata ---------- */
let demo=0,dz=0;
function pilot(dt){const s=stan,p=s.pl;dz-=dt;K.b=0;if(p.zn>0){if(dz<0){bufor('cios');dz=.13}return}const e=s.wr.filter(q=>q.hp>0).sort((a,b)=>abs(a.x-p.x)-abs(b.x-p.x))[0],gr=e&&s.wr.find(q=>q.a=='cios'&&(q.tr|0)<CI[KLIP(q,q.k)].t.length&&q.t>CI[KLIP(q,q.k)].t[q.tr|0]-.2&&abs(q.x-p.x)<q.T.rg+.3);K.l=K.p=0;if(gr&&p.on&&!WALKA(p)){K.b=1;p.f=sign(gr.x-p.x)||p.f;return}if(!e){if(PO.dach&&s.fala>=FALE.length){K[p.x<MASZT?'p':'l']=1;return}K.p=1;if(dz<0&&random()<.02){bufor('skok');dz=.5}return}const d=e.x-p.x;const po=s.po.find(q=>!q.od&&(p.x-q.x)*q.vx>0&&abs(q.x-p.x)<(q.fala?1.8:2.6));if(po&&p.on&&!WALKA(p)){if(po.fala){bufor('skok')}else{K.b=1;p.f=-sign(po.vx)}return}if(e.T.lata){if(abs(d)>1)K[d>0?'p':'l']=1;if(dz<0){if(p.en>30&&abs(d)<8){p.f=sign(d)||p.f;bufor('wiazka');dz=.7}else if(p.on&&abs(d)<1.8){bufor('skok');dz=.22}else if(!p.on){bufor('cios');dz=.16}}return}if(e.k=='tar'&&!(e.otw>0)&&dz<0&&abs(d)<1.9){K.u=1;K.l=K.p=0;bufor('ciezki');dz=.35;return}if(abs(d)>1.45)K[d>0?'p':'l']=1;if(dz<0&&abs(d)<2){K.u=random()<.7?1:0;bufor(random()<.78?'cios':random()<.6?'ciezki':'wiazka');dz=random()<.15?.5:.13;if(e.a=='lot'&&p.on&&random()<.6)bufor('skok')}else if(dz<0&&abs(d)<7&&random()<.05){bufor('wiazka');dz=.6}}
/* ostatnie metry przed rogiem: bohater biegnie sam, a krok i kamera schodzą się z pierwszą klatką ujęcia */
const ROG=66,KROK=1.3027/4.95;
function dobieg(dt){const s=stan,p=s.pl;for(const q in K)K[q]=0;K.p=1;p.buf=null;if(s.auto.po&&(s.auto.po-=dt)<=0){wejscie();return}if(!s.auto.po&&p.a=='bieg'&&p.x>60.5&&p.x<ROG){const c=dl('bieg'),e=((p.t+(ROG-p.x)*KROK)%c+c*1.5)%c-c/2;p.t-=e*min(1,dt*4.5)}}
function krok(dt0){const s=stan;if(s.stop>0){s.stop-=dt0;return}if(s.st>0){s.st-=dt0;if(s.st<=0){s.sl=1;s.zt=1}}const dt=dt0*(s.st>0?s.sl:1);s.czas+=dt;if(demo)pilot(dt);if(s.auto)dobieg(dt);s.ct-=dt;if(s.ct<=0)s.cios=0;
  krokB(dt);pogoda(dt0);krokP(dt*(s.zw>0?.25:1));if(s.rada&&(s.rada.t-=dt0)<0)s.rada=null;if(!s.rada&&s.kol.length)s.rada={t:6,n:s.kol.shift()};krokF(dt);s.zw-=dt;for(const e of s.wr)krokW(e,dt*(s.zw>0?.25:1));s.styl=max(0,s.styl-dt*(s.ct>0?2.5:11));
  for(const w of s.pw){w.t+=dt;if(w.t>.6&&!w.b){w.b=1;DZ.huk();s.bl.push({x:w.x,z:w.z+1,r:250,c:CY,t:0,a:0,k:1});odlam(w.x,w.z+1,24,CJ,7);for(const e of s.wr)if(e.hp>0&&abs(e.x-w.x)<2&&abs(e.z-w.z)<1.8)trafienie(e,24,{w:1,m:1,kb:5,lan:1,d:sign(e.x-w.x)||1})}}s.pw=s.pw.filter(w=>!w.b);
 s.wr=s.wr.filter(e=>!(e.g>1.5));const zy=s.wr.some(e=>e.hp>0);
  if(!zy&&s.fala>s.wyb){s.wt=(s.wt||0)+dt0;if(s.wt>1&&s.pl.on&&s.pl.hp>0&&!WALKA(s.pl)){s.wt=0;s.wyb=s.fala;s.fala<FALE.length?oddech():wybor()}}
  else if(!zy&&s.fala<FALE.length&&s.pl.x>FALE[s.fala][0]){s.pkt={x:s.pl.x,f:s.fala,pk:[...s.pk],po:ETAP,hp:s.pl.hp,en:s.pl.en,pok:s.pok,czas:s.czas};autozapis(1);const L=FALE[s.fala++][1];L.forEach((k,i)=>dodaj(k,clamp(s.pl.x+(i%2?-1:1)*(W/M*.5+1+i*.5),LEWO(),62.8)));const nb=L.filter(k=>k=='szef').length;s.cel=L.includes('dyr')?'Pokonaj Dyrygenta':L.includes('zar')?'Pokonaj Zarządcę':nb?['','Pokonaj Egzekutora','Pokonaj obu Egzekutorów','Pokonaj trzech Egzekutorów'][nb]:'Odeprzyj atak'}
  else if(!zy&&s.fala>=FALE.length&&PO.dach){if(!s.grom&&!s.koniec){s.cel='Stań pod iglicą i złap piorun';if(abs(s.pl.x-MASZT)<.9&&s.pl.on&&s.pl.hp>0)s.grom={t:0,x:s.pl.x}}}
  else if(!zy&&s.fala>=FALE.length&&!s.koniec){s.wyjscie=1;s.cel=filmDalej()?['Biegnij do rogu ulicy','Biegnij do schodów','Zejdź na nabrzeże','Zejdź do metra','Wyjdź na most'][MI]:ETAPY[ETAP+1]?.m==6?'Biegnij do wieżowca':'Biegnij dalej';if(s.pl.x>59.5&&!s.auto)s.auto={o:s.kx-s.pl.x,x:s.pl.x}}else if(!zy&&!s.koniec)s.cel='Idź w prawo';
  if(s.grom)krokGrom(dt0);
  for(const c of s.cz){c.t+=dt;c.vz-=13*dt;c.x+=c.vx*dt;c.z+=c.vz*dt;c.a+=c.w*dt;if(c.z<0){c.z=0;c.vz*=-.35;c.vx*=.6}}s.cz=s.cz.filter(c=>c.t<c.l);
  for(const L of[s.bl,s.wi])for(const c of L)c.t+=dt;s.bl=s.bl.filter(c=>c.t<(c.k?.5:.16));s.wi=s.wi.filter(c=>c.t<.32);for(const n of s.na)n.u+=dt0;s.na=s.na.filter(n=>n.u<1.1);
  for(const i of[0,1]){for(const q of s.sm[i])q.t+=dt;s.sm[i]=s.sm[i].filter(q=>q.t<.13)}
  s.kam-=dt0;const p=s.pl,hw=W/2/M;if(s.auto&&!s.auto.po){const u=smo(clamp((p.x-s.auto.x)/(ROG-.3-s.auto.x),0,1));s.kx=min(p.x+lerp(s.auto.o,1.494,u),PO.dl-hw);s.kino=u}else{s.kx=clamp(s.auto?p.x+1.494:lerp(s.kx,p.x+p.f*.9+p.vx*.12,1-(s.kam>0?.82:.03)**dt0),hw,max(hw,(s.wyjscie?PO.dl:64)-hw));if(s.kino>0)s.kino=max(0,s.kino-dt0*1.2)}s.ky=lerp(s.ky,clamp((p.z-1.3)*M*.75,0,900-H),1-.02**dt0);s.zm=lerp(s.zm,s.zt,1-.004**dt0);s.wst*=.0008**dt0}
/* ---------- obraz ---------- */
const X=x=>(x-stan.kx)*M+W/2,Z=z=>H-STOPA+stan.ky-z*M;
function warstwa(L,w,h,ppm,podn,kv){const f=ppm/M,F=1-(1-f)*gleb,off=stan.kx*M*F-W/2,tot=w*L.length,y=H-h+stan.ky*(1-(1-kv)*gleb)-podn;let x=-(((off%tot)+tot)%tot);for(;x<W;x+=tot)L.forEach((k,i)=>{const a=x+i*w;if(a<W&&a+w>0)g.drawImage(IM[k],floor(a),floor(y),w+1,h)})}
/* wszystkie postacie idą do jednego obrazu WebGL; jeszcze raz odwrócone dają odbicie w mokrym asfalcie */
function obsada(){const s=stan,w=max(2,cv.width),h=max(2,cv.height);if(kg.width!=w||kg.height!=h){kg.width=w;kg.height=h}
  const L=s.wr.filter(e=>e.c).map(e=>({c:e.c,al:e.g?max(0,1-e.g/1.5):e.al??1,bi:e.biel>0})),p=s.pl;L.push({c:p.c,al:p.mig>0&&p.hp>0&&p.a!='traf'&&floor(p.mig*20)%2?.45:1,bi:p.biel>0});
  glRysuj(L,s.kx,(H/2-STOPA+s.ky)/M,W/M,H/M)}
function cien(o){const h=pod(o.x,o.z+.02);if(h<.05)return;g.fillStyle='rgba(0,0,0,.55)';g.beginPath();g.ellipse(X(o.x)-8,Z(h)+3,46*(o.T?.sz?1.5:1),7,0,0,7);g.fill()}
function smuga(L){if(L.length<3)return;L=gladko(L);for(const[c,q]of[[CY,0],[CJ,.62]]){g.fillStyle=c;g.beginPath();L.forEach((p,i)=>g[i?'lineTo':'moveTo'](X(p.x),Z(p.z)));for(let i=L.length-1;i>=0;i--){const p=L[i],u=i/(L.length-1),v=(1-u)*1+u*q;g.lineTo(X(lerp(p.x2,p.x,v)),Z(lerp(p.z2,p.z,v)))}g.fill()}}
/* krzywa Catmulla-Roma przez punkty smugi */
function gladko(L){const r=[],k=['x','z','x2','z2'];for(let i=0;i<L.length-1;i++){const a=L[max(0,i-1)],b=L[i],c=L[i+1],d=L[min(L.length-1,i+2)];for(let q=0;q<4;q++){const u=q/4,o={};for(const n of k)o[n]=b[n]+.5*u*(c[n]-a[n]+u*(2*a[n]-5*b[n]+4*c[n]-d[n]+u*(3*(b[n]-c[n])+d[n]-a[n])));r.push(o)}}r.push(L[L.length-1]);return r}
/* ---------- pogoda ---------- */
/* podmuch: 0-1, przychodzi falami; na deszcz, pył, śmieci i płaszcze działa ten sam wiatr */
const podmuch=t=>{const a=sin(t*.41+.6)*.6+sin(t*.173)*.5+sin(t*.97+2)*.25;return smo(clamp((a-.12)/.7,0,1))*(1+.22*sin(t*3.1)+.12*sin(t*7.3))};
const deszcz=Array.from({length:430},()=>[random(),random(),rr(.5,1.4)]),pyl=Array.from({length:130},()=>({x:random(),y:random(),s:rr(.4,1.5),f:random()*6})),
  smiec=Array.from({length:16},(_,i)=>({x:rr(-9,9),z:rr(0,2),vx:0,vz:0,a:random()*6,b:random()*6,r:i%4==3?rr(.05,.08):rr(.09,.2),k:i%4,l:rr(.75,1.2),z0:rr(-.75,.35)}));
let CZP=0;
function pogoda(dt){const s=stan,P=PO.pog;CZP+=dt;burza(dt);let cel=P.w+P.p*podmuch(CZP);
  if(PO.pociag){s.tp+=dt;if(!s.poc&&s.tp>7){s.poc={x:s.kx-62};s.tp=0;DZ.pociag()}if(s.poc){s.poc.x+=27*dt;const d=s.poc.x+25-s.kx;cel+=9*smo(clamp(1-abs(d+2)/34,0,1));if(abs(d)<26)wstrzas(1.6);if(s.poc.x>s.kx+14){s.poc=null;s.tp=-rr(4,10)}}}
  s.wia=lerp(s.wia,cel,1-.12**dt);WIATR=s.wia;
  if(ac&&gD){const n=ac.currentTime;gD.gain.setTargetAtTime(.05*min(1.6,P.d),n,.4);gW.gain.setTargetAtTime(min(.3,abs(s.wia)*.022),n,.25);fW.frequency.setTargetAtTime(240+abs(s.wia)*42,n,.3)}
  const hw=W/2/M+1.2;for(const q of smiec){const u=(q.x-s.kx+hw*400)%(2*hw)-hw,gr=0,w=s.wia*q.l;if(q.z<=gr+.01){const od=max(0,abs(w)-2.2);q.vx=lerp(q.vx,od?w*.45:0,1-.02**dt);if(od&&random()<dt*od*.55)q.vz=rr(.8,1.4)+abs(w)*.16;q.z=0}else{q.vx=lerp(q.vx,w,1-.2**dt);q.vz+=(-1.5-q.vz*.9+sin(CZP*2.3+q.b)*abs(w)*.42)*dt;q.a+=dt*(q.vx*1.1+2*sin(CZP*3+q.b))}
    q.x+=q.vx*dt;q.z=max(0,q.z+q.vz*dt);if(q.z>4.6)q.vz=min(q.vz,-.3);if(q.z==0&&q.vz<0)q.vz=0;q.u=u}}
function pada(){const s=stan,P=PO.pog,sl=s.st>0?s.sl:1,wi=s.wia||0,zm=.8+.2*sin(CZP*.31),n=min(430,floor(230*P.d*zm*(RM?.6:1)*max(1,W/1500)));
  if(P.pyl>0){const m=floor(130*P.pyl*(RM?.4:1));for(let i=0;i<m;i++){const q=pyl[i];q.x+=(wi*M*.55*q.s/W+.004*sin(CZP*1.7+q.f))*.0166*sl;q.y+=(.012*sin(CZP*1.3+q.f*2)-.006+abs(wi)*.004*sin(CZP*4+q.f))*.0166*8*sl;const x=(((q.x*W-s.kx*M*(.5+.6*q.s))%W)+W)%W,y=(((q.y%1)+1)%1)*(H-60),l=min(26,abs(wi)*2.1*q.s);g.fillStyle=i%5?'rgba(255,255,255,.62)':'rgba(20,20,20,.55)';g.fillRect(x-l/2,y,2+l,1+1.3*q.s)}}
  if(P.sm>0&&(s.kino||0)<1){g.globalAlpha=1-(s.kino||0);const m=floor(16*P.sm);for(let i=0;i<m;i++){const q=smiec[i],x=W/2+q.u*M,y=Z(q.z)-q.z0*22+8,R=q.r*M,c=cos(q.a),d=sin(q.a),sk=q.z>0?.35+.65*abs(cos(q.b+q.a*.7)):.32;g.save();g.translate(x,y);g.transform(c,d,-d*sk,c*sk,0,0);if(q.k==3){g.fillStyle='#141414';g.fillRect(-R*.6,-R,R*1.2,R*2);g.fillStyle='#e8e8e8';g.fillRect(-R*.6,-R*.35,R*1.2,R*.5)}else{g.fillStyle=q.k==1?'#bdbdbd':'#f2f2f2';g.beginPath();g.moveTo(-R,-R*.7);g.lineTo(R*.9,-R*.8);g.lineTo(R,R*.65);g.lineTo(-R*.85,R*.75);g.fill();g.fillStyle='rgba(0,0,0,.5)';for(let k=0;k<4;k++)g.fillRect(-R*.7,-R*.5+k*R*.3,R*(k?1.3:.8),R*(k?.07:.16));g.fillStyle='rgba(0,0,0,.18)';g.beginPath();g.moveTo(R*.1,-R*.75);g.lineTo(R*.9,-R*.8);g.lineTo(R,R*.65);g.lineTo(R*.1,R*.7);g.fill()}g.restore()}g.globalAlpha=1}
  if(n<1)return;const v=1.82*H,k=wi*M*1.25/v;g.fillStyle='rgba(255,255,255,.8)';
  for(let i=0;i<n;i++){const d=deszcz[i];d[1]+=.0166*v/H*d[2]*sl;d[0]+=.0166*wi*M*1.25*d[2]/(W*1.3)*sl;if(d[1]>1){d[1]=-.08;d[0]=random()}const x=((d[0]*W*1.3-s.kx*M*d[2]*.6)%(W*1.1)+W*1.1)%(W*1.1),y=d[1]*H,l=(20+10*min(1.8,P.d))*d[2],dx=clamp(k,-1.1,1.1)*l,b=1.7*d[2];g.beginPath();g.moveTo(x,y);g.lineTo(x+b,y);g.lineTo(x+dx,y+l);g.fill()}
  // rozbryzgi na ziemi; w ulewie nad jezdnią unosi się wodna mgła
  g.fillStyle='rgba(255,255,255,.75)';for(let i=floor(n/11);i>0;i--){const x=random()*W,y=Z(0)+rr(-16,110),h=rr(3,8);g.fillRect(x-4,y-h*.6,1.4,h*.6);g.fillRect(x,y-h,1.4,h);g.fillRect(x+4,y-h*.5,1.4,h*.5)}
  if(P.d>1){const y=Z(0),q=g.createLinearGradient(0,y-90,0,y+110),a=.2*(P.d-1)*zm;q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.5,`rgba(255,255,255,${a})`);q.addColorStop(1,`rgba(255,255,255,${a*.4})`);g.fillStyle=q;g.fillRect(-20,y-90,W+40,220)}}
function rysujPociag(){const s=stan,y=floor(H-900+s.ky);for(let i=0;i<4;i++){const a=X(s.poc.x+i*12.8);if(a<W&&a+1536>0)g.drawImage(IM[i==3?'w1':'w0'],floor(a),y,1537,900)}}
function rysujDrony(){const s=stan;for(const e of s.wr){if(!e.T.lata||e.g>1)continue;const x=X(e.x),y=Z(e.z),w=156,h=96;g.save();g.translate(x,y);g.scale(e.f<0?-1:1,1);g.rotate(clamp(e.vx*e.f*.045,-.4,.4)+(e.ogl>0?sin(e.t*30)*.35:0)+(e.nur?.35:0));if(e.biel>0)g.filter='brightness(9)';g.drawImage(IM.dr,-w/2,-h/2,w,h);g.filter='none';
    for(const[a,b]of[[-51,-10],[-26,-26],[54,-18],[27,-1]]){g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2.4;const q=e.t*46+a;g.beginPath();g.moveTo(a-cos(q)*20,b-7-sin(q)*4);g.lineTo(a+cos(q)*20,b-7+sin(q)*4);g.stroke()}
    if(e.cz>0){g.fillStyle=RE;const r=6+16*(1-e.cz/.75);g.globalAlpha=.55+.45*sin(e.cz*60);g.beginPath();g.arc(29,17,r,0,7);g.fill();g.globalAlpha=1}g.restore();
    if(e.cz>0&&!e.ud2){const p=s.pl;g.strokeStyle='rgba(255,18,64,.6)';g.lineWidth=2;g.setLineDash([10,8]);g.beginPath();g.moveTo(x+e.f*29,y+17);g.lineTo(X(p.x),Z(p.z+1));g.stroke();g.setLineDash([])}}}
function rysujPociski(){const s=stan;
  for(const e of s.wr)if(e.mierz&&e.hp>0&&!e.o){const J=e.c.J[12],l=hypot(e.mierz[0]-J[0],e.mierz[1]-J[2])||1,a=(e.mierz[0]-J[0])/l,b=(e.mierz[1]-J[2])/l,x=X(J[0]+a*.62),y=Z(J[2]+b*.62),u=e.cz>.8;g.strokeStyle=u?RE:'rgba(255,18,64,.62)';g.lineWidth=u?5:2;g.beginPath();g.moveTo(x,y);g.lineTo(x+a*W,y-b*W);g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(x,y,u?8:4,0,7);g.fill()}
  for(const q of s.po){const x=X(q.x),y=Z(q.z);if(q.fala){const f=sign(q.vx),u=q.r*(q.t>1.3?max(0,(1.6-q.t)/.3):1);for(const[c,k]of[[RE,1],['#ffd6dd',.5]]){g.fillStyle=c;g.beginPath();g.moveTo(x-f*70*k*u,y+4);g.quadraticCurveTo(x+f*18*k,y-20*u,x+f*4*k,y-112*u*(.55+.45*k));g.quadraticCurveTo(x+f*62*k*u,y-46*u,x+f*48*k,y+4);g.fill()}continue}
    if(q.kw&&!q.od){const a=atan2(-q.vz,q.vx);g.save();g.translate(x,y);g.rotate(a);for(const[c,r]of[['#7a0620',13],[RE,10],['#ffd6dd',4]]){g.fillStyle=c;g.beginPath();g.moveTo(-r*2.4,0);g.quadraticCurveTo(-r*.4,-r,r*.5,-r*.8);g.arc(r*.3,0,r*.85,-PI/2,PI/2);g.quadraticCurveTo(-r*.6,r,-r*2.4,0);g.fill()}g.restore();continue}
    const l=hypot(q.vx,q.vz),a=q.vx/l,b=-q.vz/l,C=q.od?[CY,CJ]:[RE,'#fff'];g.lineCap='round';for(const[c,w,n]of[[C[0],11,.055],[C[1],4.5,.035]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x-a*l*n*M*.9,y-b*l*n*M*.9);g.lineTo(x,y);g.stroke()}g.lineCap='butt'}}
/* bliższa lina mostu przesuwa się tuż przed kamerą */
/* ---------- miasto jutra: ruch powietrzny za zabudową i hologramy przed nią ---------- */
const LOTY=Array.from({length:26},(_,i)=>({x:random()*60,p:i%3,v:rr(3.5,8)*(i%2?1:-1),z:rr(0,1),s:rr(.8,1.25),r:i%4}));
function powietrze(){const s=stan;if(PO.pociag||s.kino>=1)return;const al=1-(s.kino||0),K=[[.3,8.2,.42,'#a9a9a9'],[.46,6.7,.62,'#6f6f6f'],[.66,5.6,.86,'#2b2b2b']];
  for(const[pl,[f0,h0,sk,c]]of K.entries()){const F=1-(1-f0)*gleb,R=W/M/1.0+14;for(const q of LOTY){if(q.p!=pl)continue;const x=(((q.x+q.v*CZP*sk-s.kx*F)%R)+R)%R*M-7*M,y=H-STOPA+s.ky*F-(h0+q.z*1.5+.1*sin(CZP*.9+q.x))*M*.86,d=sign(q.v),k=q.s*sk;if(x<-200||x>W+200||y<-40)continue;g.save();g.translate(x,y);g.scale(d*k,k);g.globalAlpha=al;
      g.fillStyle=c;g.beginPath();if(q.r==0){g.moveTo(-62,-6);g.lineTo(-54,-22);g.lineTo(40,-22);g.lineTo(66,-6);g.lineTo(58,8);g.lineTo(-56,8)}else if(q.r==3){g.moveTo(-26,2);g.lineTo(-18,-8);g.lineTo(18,-8);g.lineTo(30,0);g.lineTo(16,7);g.lineTo(-20,7)}else{g.moveTo(-44,0);g.lineTo(-34,-12);g.lineTo(4,-15);g.lineTo(42,-1);g.lineTo(34,8);g.lineTo(-38,8)}g.fill();
      g.fillStyle='#fff';if(q.r==0)for(let i=0;i<6;i++)g.fillRect(-46+i*15,-16,9,5);else g.fillRect(-6,-10,q.r==3?14:24,3.4);g.fillRect(q.r==0?58:q.r==3?26:36,-3,7,4);g.fillStyle=RE;g.globalAlpha=al*(.6+.4*sin(CZP*5+q.x));g.fillRect(q.r==0?-63:q.r==3?-27:-45,-4,5,5);
      g.globalAlpha=al*.8;g.fillStyle=CY;g.fillRect(q.r==3?-14:-30,9,q.r==3?26:q.r?52:84,3);g.globalAlpha=al*.16;g.beginPath();g.moveTo(-20,12);g.lineTo(20,12);g.lineTo(6,46);g.lineTo(-6,46);g.fill();g.restore()}}g.globalAlpha=1}
/* hologramy: [miejsce, wysokość, rodzaj (0 oko, 1 pierścień z napisem, 2 kolumna danych), napis] */
const HOLO=[[[12.8,4.6,1,'SEN'],[39.6,4.9,0],[48.2,4.3,2]],[[12.2,3.7,2],[33.6,3.9,1,'KINO'],[59.2,3.8,0]],[[11.6,4.1,1,'RADIO'],[31.6,4.3,2],[47.6,4.4,0]],[[9.6,4.2,2],[35.2,4.5,0],[62.2,3.6,1,'PORT']],[[12.4,3.5,1,'CISZA'],[44.4,3.4,2],[60.6,3.5,0]],[[10.4,3.4,2],[29.8,4.4,1,'MOST'],[46.9,4.2,0]]];
function hologramy(){const s=stan,al0=1-(s.kino||0);if(al0<=0)return;for(const[hx,hz,r,t]of HOLO[MI]||[]){const x=X(hx),y=Z(hz);if(x<-160||x>W+160)continue;const m=sin(CZP*23+hx)*sin(CZP*7.1+hx*3)>.93?.25:1,al=al0*m,q=CZP*.7+hx;g.save();g.translate(x,y);g.globalAlpha=al*.08;g.fillStyle=CY;g.beginPath();g.moveTo(-5,Z(0)-y-8);g.lineTo(5,Z(0)-y-8);g.lineTo(62,34);g.lineTo(-62,34);g.fill();g.strokeStyle=g.fillStyle=CY;g.globalAlpha=al*.85;g.lineWidth=2.4;
    if(r==0){g.beginPath();g.moveTo(-64,0);g.quadraticCurveTo(0,-50,64,0);g.quadraticCurveTo(0,50,-64,0);g.stroke();const w=10*sin(q*1.3);g.beginPath();g.arc(w,0,19,0,7);g.stroke();g.beginPath();g.arc(w,0,8,0,7);g.fill();for(let i=0;i<10;i++){const a=q+i*PI/5;g.beginPath();g.moveTo(w+cos(a)*23,sin(a)*23);g.lineTo(w+cos(a)*28,sin(a)*28);g.stroke()}}
    else if(r==1){for(const[R,v]of[[60,1],[52,-1.6]]){g.beginPath();g.ellipse(0,0,R,R*.32,0,q*v,q*v+4.6);g.stroke()}g.font='800 36px "Big Shoulders Display","Arial Narrow",sans-serif';g.textAlign='center';g.globalAlpha=al*.95;const sx=cos(q*.5);g.scale(abs(sx)<.08?.08:abs(sx),1);g.fillText(t,0,-14)}
    else for(let i=0;i<9;i++){const w=14+58*abs(sin(i*2.3+floor(CZP*3+i)*1.7));g.globalAlpha=al*(i%3?.55:.95);g.fillRect(-w/2,-44+i*11,w,i%3?3:6)}
    g.globalAlpha=al*.3;for(let i=0;i<7;i++){const yy=-52+((i*16+CZP*22)%112);g.fillRect(-66,yy,132,1)}g.restore()}g.globalAlpha=1}
/* ---------- to, co robią nowe frakcje ---------- */
function rysujKaluze(){for(const k of stan.kal){const x=X(k.x),y=Z(k.z)+5,u=min(1,k.t*6)*(k.t>4.6?max(0,(5.5-k.t)/.9):1),r=k.r*M*u;for(const[c,q,o]of[['#7a0620',1,0],[RE,.86,0],['#ff8aa0',.34,-.3]]){g.fillStyle=c;g.beginPath();for(let i=0;i<=18;i++){const a=i/18*2*PI,w=1+.12*sin(i*2.7+k.x*9)+.03*sin(CZP*5+i);g.lineTo(x+o*r+cos(a)*r*q*w,y+o*4+sin(a)*r*.15*q*w)}g.fill()}g.fillStyle='#ffd6dd';for(let i=0;i<3;i++){const u=(k.t*1.4+i*.37)%1;g.globalAlpha=1-u;g.beginPath();g.arc(x+sin(i*4+k.x*7)*r*.6,y-u*20,2.5+2*u,0,7);g.fill()}g.globalAlpha=1}}
function falista(x0,y0,x1,y1,am,f,sz){g.lineWidth=sz;g.beginPath();const n=22,l=hypot(x1-x0,y1-y0)||1,nx=-(y1-y0)/l,ny=(x1-x0)/l;for(let i=0;i<=n;i++){const u=i/n,q=sin(u*11-CZP*17+f)*am*sin(PI*u);g[i?'lineTo':'moveTo'](lerp(x0,x1,u)+nx*q,lerp(y0,y1,u)+ny*q)}g.stroke()}
function rysujFrakcje(){const s=stan,p=s.pl;
  for(const e of s.wr){if(e.hp<=0||e.T.lata)continue;
    if(e.k=='lac'&&!(e.wyl>0)){const J=e.c.J[8],x=X(J[0]),y=Z(J[2]-.3);for(const q of s.wr)if(q!=e&&q.hp>0&&abs(q.x-e.x)<5.2){const a=X(q.x),h=q.T.h*M,b=Z(q.z+(q.T.lata?0:q.T.h*.5)),mo=q.osl>0;g.strokeStyle=RE;g.globalAlpha=mo?.95:.4;falista(x,y,a,b,9,q.x,mo?3:1.6);g.globalAlpha=mo?.9:.34;g.lineWidth=mo?5:2;g.beginPath();for(let i=0;i<=6;i++){const w=i*PI/3+PI/6;g.lineTo(a+cos(w)*(q.T.lata?46:h*.4),b+sin(w)*(q.T.lata?40:h*.6))}g.stroke()}g.globalAlpha=1}
    if(e.mar&&e.mar.hp>0){const A=e.mar.c.J[4],x=X(A[0]),y=Z(A[2]+.15);g.strokeStyle=RE;g.globalAlpha=.55;g.lineWidth=1.5;for(const i of[4,8,12]){const J=e.c.J[i],a=X(J[0]),b=Z(J[2]+(i==4?.2:0));g.beginPath();g.moveTo(x,y);g.quadraticCurveTo((x+a)/2,min(y,b)-130+14*sin(CZP*3+i),a,b);g.stroke()}g.globalAlpha=1}
    if(e.k=='zar'&&e.czaruje){for(const i of[8,12]){const J=e.c.J[i],x=X(J[0]),y=Z(J[2]),r=10+5*sin(CZP*31+i);g.fillStyle=RE;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x,y,r*.45,0,7);g.fill()}if(e.gro&&e.co=='chwyt'&&e.mierz){const J=e.c.J[12],a=atan2(e.mierz[1]-J[2],e.mierz[0]-J[0]);g.strokeStyle='rgba(255,18,64,.62)';g.lineWidth=2;g.setLineDash([12,9]);g.beginPath();g.moveTo(X(J[0]),Z(J[2]));g.lineTo(X(J[0]+cos(a)*14),Z(J[2]+sin(a)*14));g.stroke();g.setLineDash([])}}}
  for(const q of s.psi){const x=X(q.x),y=Z(q.z),a=clamp((q.mx-q.r)/2,0,1);for(const[k,w,o]of[[0,9,1],[-.22,4,.7],[-.42,2,.45]]){const r=(q.r+k)*M;if(r<4)continue;g.strokeStyle=k?'#ff8aa0':RE;g.globalAlpha=a*o;g.lineWidth=w;g.beginPath();for(let i=0;i<=72;i++){const t=i/72*2*PI,v=r+7*sin(t*14+CZP*26)*(k?0:1);g.lineTo(x+cos(t)*v,y+sin(t)*v)}g.stroke()}g.globalAlpha=1}
  if(p.zn>0&&p.znk){const x=X(p.x),y=Z(p.z+1),J=p.znk.c.J;g.strokeStyle=RE;for(const i of[8,12]){g.globalAlpha=.9;falista(X(J[i][0]),Z(J[i][2]),x,y,16,i,5);g.globalAlpha=.6;g.strokeStyle='#ff8aa0';falista(X(J[i][0]),Z(J[i][2]),x,y,24,i+2,2);g.strokeStyle=RE}g.globalAlpha=.95;g.lineWidth=3.5;for(let i=0;i<3;i++){g.beginPath();g.ellipse(x,y-50+i*50,58+6*sin(CZP*9+i),15,.12*sin(CZP*4+i),0,7);g.stroke()}g.globalAlpha=1}}
function rysujStan(){const s=stan,p=s.pl;   // skutki ataków psychotronicznych na ekranie
  if(p.odw>0||p.zn>0){const a=p.zn>0?.42:min(.32,p.odw*.3),q=g.createRadialGradient(W/2,H/2,H*.5,W/2,H/2,H*1.05);q.addColorStop(0,'rgba(255,18,64,0)');q.addColorStop(1,`rgba(255,18,64,${a})`);g.fillStyle=q;g.fillRect(0,0,W,H);if(!RM){g.fillStyle='rgba(0,0,0,.09)';for(let y=(CZP*60)%7;y<H;y+=7)g.fillRect(0,y,W,2)}}
  const F='800 34px "Big Shoulders Display","Arial Narrow",sans-serif',napisz=(t,x,y)=>{g.font=F;g.textAlign='center';g.lineWidth=7;g.lineJoin='round';g.strokeStyle='#000';g.strokeText(t,x,y);g.fillStyle='#fff';g.fillText(t,x,y)};
  if(p.zn>0){const x=clamp(X(p.x),170,W-170),y=Z(p.z+2.75),w=190;napisz(PAD.on?'Uderzaj w '+nazwaA('cios')+'!':DOTYK?'Stukaj w Cios!':'Uderzaj w klawisze!',x,y);g.fillStyle='#000';g.fillRect(x-w/2-3,y+10,w+6,14);g.fillStyle=CY;g.fillRect(x-w/2,y+13,w*clamp(1-p.zn/p.zn0,0,1),8)}
  else if(p.odw>0){const x=X(p.x),y=Z(p.z+2.2);g.strokeStyle=RE;g.lineWidth=5;for(const d of[-1,1]){const o=26+5*sin(CZP*8);g.beginPath();g.moveTo(x+d*o,y);g.lineTo(x+d*(o-20),y);g.moveTo(x+d*(o-12),y-8);g.lineTo(x+d*(o-20),y);g.lineTo(x+d*(o-12),y+8);g.stroke()}}}
function linyMostu(){const s=stan,f=1+.62*gleb,al=1-(s.kino||0);if(al<=0)return;g.globalAlpha=al;const m=38*M*1.15,off=s.kx*M*f+900,y0=215+s.ky*1.3,zl=x=>{const u=(((x+off)%m)+m)%m/m*2-1;return y0-900*u*u};g.strokeStyle=g.fillStyle='#000';g.lineWidth=22;g.beginPath();for(let x=-20;x<=W+20;x+=20)g[x<0?'moveTo':'lineTo'](x,zl(x));g.stroke();
  const d=430;for(let x=-(((off%d)+d)%d);x<W+10;x+=d){const p=abs(x-X(s.pl.x));g.globalAlpha=al*(1-.6*max(0,1-p/120));g.lineWidth=5;g.beginPath();g.moveTo(x,zl(x));g.lineTo(x,H+20);g.stroke();g.fillRect(x-12,zl(x)-17,24,34)}g.globalAlpha=1}
function rysuj(){const s=stan,p=s.pl;g.setTransform(S,0,0,S,0,0);g.save();const w=s.wst;if(s.zm>1.002){const cx=X(p.x),cy=Z(p.z+1);g.translate(cx,cy);g.scale(s.zm,s.zm);g.translate(-cx,-cy)}g.translate(rr(-w,w),rr(-w,w)*.7);
  const sk=max(W/1500,H/860),nw=1600*sk;g.drawImage(IM.n0,(W-nw)*lerp(.2,.8,s.kx/64),H-900*sk+s.ky*.06,nw,900*sk);if(PO.tyl&&s.kino>0){g.fillStyle=`rgba(119,119,119,${s.kino})`;g.fillRect(0,0,W,H)}   // w ujęciach nad dachami niebo jest bez księżyca
  if(!PO.dach)wiezeWDali();if(PO.tyl){const T=PO.tyl,F=min(T.max||.6,1-(1-T.f)*gleb),q=T.x0*(1-F);T.k.forEach((k,i)=>{const a=(i*12.8-s.kx*F-q)*M+W/2;if(a<W&&a+1536>0)g.drawImage(IM[k],floor(a),floor(H-900+s.ky*T.v),1537,900)});if(s.poc)rysujPociag();if(PO.dach)wiezeWDali()}
  else{warstwa(['d0','d1'],910,468,19.5,172,.18);warstwa(['m0','m1','m2'],941,529,45.6,128,.5)}
  powietrze();
  PO.kafle.forEach((k,i)=>{const a=X(i*12.8);if(a<W&&a+1536>0)g.drawImage(IM[k],floor(a),floor(H-900+s.ky),1537,900)});
  blyskNieba();hologramy();rysujKaluze();
  // odbicia w mokrym asfalcie
  obsada();g.save();g.beginPath();g.rect(-50,Z(0)+6,W+100,400);g.clip();g.globalAlpha=.36;g.translate(0,2*Z(0)+4);g.scale(1,-1);g.drawImage(kg,0,0,W,H);g.restore();
  // snopy lamp
  g.globalCompositeOperation='screen';for(const l of LAMPY){const a=X(l+1.35),y=Z(5.45);if(a<-420||a>W+420)continue;const q=g.createLinearGradient(0,y,0,Z(0));q.addColorStop(0,'rgba(255,255,255,.5)');q.addColorStop(1,'rgba(255,255,255,.05)');g.fillStyle=q;g.beginPath();g.moveTo(a-22,y);g.lineTo(a+22,y);g.lineTo(a+330,Z(0)+10);g.lineTo(a-330,Z(0)+10);g.fill()}g.globalCompositeOperation='source-over';
  // powidoki: odbicie bohatera wycięte z obrazu w chwili uniku
  for(const w of s.pw){if(!w.im){const c=w.im=document.createElement('canvas'),a=260*S,b=290*S;c.width=a;c.height=b;const q=c.getContext('2d');q.drawImage(kg,(X(w.x)-130)*S,(Z(w.z)-270)*S,a,b,0,0,a,b);q.globalCompositeOperation='source-in';q.fillStyle=CY;q.fillRect(0,0,a,b)}g.globalAlpha=.45+.35*sin(w.t*40);g.drawImage(w.im,X(w.x)-130,Z(w.z)-270,260,290);g.globalAlpha=1}
  for(const e of s.wr)if(!(e.g>1)&&e.c)cien(e);cien(p);for(const e of s.wr)if(e.T.lata&&!(e.g>1)){const h=pod(e.x,e.z),q=clamp(1.2-(e.z-h)*.22,.3,1);g.fillStyle=`rgba(0,0,0,${.4*q})`;g.beginPath();g.ellipse(X(e.x),Z(h)+4,40*q,6*q,0,0,7);g.fill()}g.drawImage(kg,0,0,W,H);rysujDrony();
  for(const e of s.wr){if(e.hp>0){const x=X(e.x),y=Z(e.z+e.T.h+.22);if(!e.T.sz&&e.hp<e.T.hp){g.fillStyle='#000';g.fillRect(x-30,y,60,8);g.fillStyle='#fff';g.fillRect(x-28,y+2,56*e.hp/e.T.hp,4)}if((e.a=='cios'&&e.t>min(.26,CI[KLIP(e,e.k)].o)&&!e.tr||e.a=='celuje'||e.gro)){const q=9+4*sin(s.czas*40);g.fillStyle=RE;g.strokeStyle='#fff';g.lineWidth=2.5;g.beginPath();g.moveTo(x,y-16-q);g.lineTo(x+q,y-16);g.lineTo(x,y-16+q);g.lineTo(x-q,y-16);g.closePath();g.fill();g.stroke()}else if(!e.T.sz&&e.hp<e.T.hp*progE()){g.fillStyle=CY;g.beginPath();g.moveTo(x-8,y-18);g.lineTo(x+8,y-18);g.lineTo(x,y-7);g.fill()}}}
  for(const L of s.sm)smuga(L);rysujPociski();rysujFrakcje();
  for(const b of s.wi){if(b.reka!=null){const w=p.c.wylot(b.reka);b.x0=w.x;b.z=w.z;b.x1=w.x+w.dx*b.l;b.z1=w.z+w.dz*b.l}const u=b.t/.32,a=(1-u)**1.5*(b.w||1),x0=X(b.x0),y0=Z(b.z),x1=X(b.x1),y1=Z(b.z1??b.z),l=hypot(x1-x0,y1-y0);g.save();g.translate(x0,y0);g.rotate(atan2(y1-y0,x1-x0));for(const[c,q]of b.c?[[b.c,40],['#ffd6dd',18],['#fff',8]]:[[CY,46],[CJ,24],['#fff',10]]){g.fillStyle=c;const h=q*a,m=min(70,l*.3);g.beginPath();if(b.zyg){const n=7,P=[];for(let i=0;i<=n;i++)P.push([l*i/n,i%n?sin(i*4.1+b.x0*9)*26:0]);for(const[x,y]of P)g.lineTo(x,y-h*.35);for(const[x,y]of P.reverse())g.lineTo(x,y+h*.35)}else{g.moveTo(0,-h*.34);g.lineTo(m,-h/2);g.lineTo(l,-h/2);g.lineTo(l,h/2);g.lineTo(m,h/2);g.lineTo(0,h*.34)}g.fill()}if(b.reka!=null){g.strokeStyle=CJ;g.lineWidth=4*a;for(const q of[10,24]){g.beginPath();g.ellipse(q+u*26,0,(5+u*5),(13+q*.35)*(1+u),0,0,7);g.stroke()}}g.restore()}
  for(const b of s.bl){const x=X(b.x),y=Z(b.z);if(b.k){const u=b.t/.5;g.strokeStyle=b.c;g.lineWidth=16*(1-u);g.beginPath();g.ellipse(x,y,b.r*(1-(1-u)**3),b.r*(1-(1-u)**3)*(b.z<.5?.16:1),0,0,7);g.stroke()}else{const u=1-b.t/.16;for(const[c,q]of[[b.c,1],['#fff',.55]]){g.fillStyle=c;g.beginPath();for(let i=0;i<22;i++){const a=b.a+i*PI/11,l=b.r*u*q*(i%2?.3:.65+.5*abs(sin(i*7.3+b.a)));g.lineTo(x+cos(a)*l,y+sin(a)*l)}g.fill()}}}
  for(const c of s.cz){const x=X(c.x),y=Z(c.z),r=c.r*(1-c.t/c.l*.6);g.fillStyle=c.c;g.beginPath();for(let i=0;i<3;i++)g.lineTo(x+cos(c.a+i*2.2)*r*1.6,y+sin(c.a+i*2.2)*r);g.fill()}
  // przedni plan: słupy i przewody tuż przed kamerą
  if(PO.przod=='most')linyMostu();else if(PO.przod!=0){const f=1+.62*gleb,off=s.kx*M*f,y=floor(H-900+s.ky*1.3);for(const[a,w,t,o,v]of[[130,220,4300,2050,0],[735,425,5200,3300,600]]){let x=-(((off%t)+t)%t)+o;for(;x<W;x+=t){g.globalAlpha=(1-.72*max(0,1-abs(x+w/2-X(p.x))/210))*(1-(s.kino||0));g.drawImage(IM.p0,a,v,w,900-v,floor(x),y+v,w,900-v)}}g.globalAlpha=1}
  mgla();pada();rysujGrom();
  g.restore();rysujStan();rysujMoc();for(const n of s.na){const x=X(n.x),y=max(64,Z(n.z)-n.u*34);g.globalAlpha=min(1,(1.1-n.u)*3);g.font='800 34px "Big Shoulders Display","Arial Narrow",sans-serif';g.textAlign='center';g.lineWidth=7;g.lineJoin='round';g.strokeStyle='#000';g.strokeText(n.t,x,y);g.fillStyle=n.c;g.fillText(n.t,x,y);g.globalAlpha=1}
  s.wr.filter(e=>e.T.sz&&!(e.g>1)).forEach((b,i,B)=>{const n=B.length,bw=min(520,W-60)/(n>1?1.6:1),x=W/2+(i-(n-1)/2)*(bw+26)-bw/2,y=26;g.fillStyle='#000';g.fillRect(x-6,y-6,bw+12,24);g.fillStyle=RE;g.fillRect(x,y,bw*max(0,b.hp)/(b.hp0??=b.hp),12);g.font='800 28px "Big Shoulders Display","Arial Narrow",sans-serif';g.textAlign='center';g.lineWidth=7;g.strokeStyle='#000';g.strokeText(b.T.n,x+bw/2,y+44);g.fillStyle='#fff';g.fillText(b.T.n,x+bw/2,y+44)});
}
function hud(){const s=stan,p=s.pl,r=ranga();$('hp').style.width=p.hp+'%';$('en').style.width=p.en+'%';$('cel').textContent=s.rada?.n||s.cel;$('cel').classList.toggle('rada',!!s.rada);$('cb').hidden=s.cios<3&&!r;$('cc').textContent=s.cios>2?s.cios+(s.cios%10>1&&s.cios%10<5&&(s.cios%100<10||s.cios%100>20)?' ciosy':' ciosów'):'';
  $('rn').textContent=r?RANGI[r-1][1]:'';const a=r?RANGI[r-1][0]:0,b=r<4?RANGI[r][0]:100;$('rb').style.width=clamp((s.styl-a)/(b-a),0,1)*100+'%'}

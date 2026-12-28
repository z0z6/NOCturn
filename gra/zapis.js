/* Konta graczy i zapisy. Wszystko leży w pamięci przeglądarki (localStorage) na tym urządzeniu; plik zapisu pozwala przenieść konto gdzie indziej.
   Cały dostęp do pamięci idzie przez SKLAD, więc serwer z kontami można kiedyś podłączyć w jednym miejscu. */
const KLUCZ='nocturn.konta.v1',SLOTY=3;
const SKLAD={trwale:true,d:null,
  czytaj(){if(this.d)return this.d;let t=null;try{t=localStorage.getItem(KLUCZ);localStorage.setItem(KLUCZ+'.p','1');localStorage.removeItem(KLUCZ+'.p')}catch{this.trwale=false}try{this.d=t?JSON.parse(t):null}catch{this.d=null}if(!this.d?.konta)this.d={konta:{},ost:null};return this.d},
  pisz(){try{localStorage.setItem(KLUCZ,JSON.stringify(this.d));this.trwale=true}catch{this.trwale=false}return this.trwale}};
const noweKonto=(id,imie)=>({id,imie,pin:null,utw:Date.now(),ost:Date.now(),auto:null,auto0:null,sloty:Array(SLOTY).fill(null),ust:{gleb:1,cisza:false,auto:true},rek:{poziom:0,pok:0,czas:0,ukonczen:0},ciosy:[],rady:[]});
const GOSC='gosc';let konto=null;
/* PIN chroni przed pomyłką i ciekawskimi na wspólnym komputerze; zapisujemy tylko skrót z solą */
const PIN_OK=!!globalThis.crypto?.subtle,hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
async function skrot(pin,sol){const e=new TextEncoder,k=await crypto.subtle.importKey('raw',e.encode(pin),'PBKDF2',false,['deriveBits']);return hex(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:e.encode(sol),iterations:120000},k,256))}
function wejdz(k){const d=SKLAD.czytaj();konto=k;k.ost=Date.now();d.konta[k.id]=k;d.ost=k.id;SKLAD.pisz();
  gleb=k.ust.gleb;$('gl').value=gleb;if(cisza!=k.ust.cisza)$('ci').click();$('az').checked=k.ust.auto;poznane.clear();for(const c of k.ciosy)poznane.add(c);for(const r in RADY)RADY[r][1]=k.rady.includes(r)?1:0;menu()}
async function zaloz(imie,pin){const d=SKLAD.czytaj();imie=imie.trim().slice(0,20);if(!imie)return'Wpisz nazwę gracza.';if(Object.values(d.konta).some(k=>k.id!=GOSC&&k.imie.toLowerCase()==imie.toLowerCase()))return'Taki gracz już tu jest. Wybierz go z listy albo podaj inną nazwę.';if(pin&&!/^\d{4,8}$/.test(pin))return'PIN musi mieć od 4 do 8 cyfr.';
  const g=d.konta[GOSC],k=noweKonto('g'+Date.now().toString(36)+Math.floor(random()*1e6).toString(36),imie);if(g){for(const q of['auto','auto0','sloty','ust','rek','ciosy','rady'])k[q]=g[q];delete d.konta[GOSC]}   // to, co gość już ugrał, przechodzi na nowe konto
  if(pin){const sol=hex(crypto.getRandomValues(new Uint8Array(12)));k.pin={sol,skrot:await skrot(pin,sol)}}wejdz(k);return''}
async function zaloguj(id,pin){const k=SKLAD.czytaj().konta[id];if(!k)return'Nie ma już takiego konta.';if(k.pin){if(!PIN_OK)return'PIN działa tylko przez https albo localhost.';if(await skrot(pin||'',k.pin.sol)!=k.pin.skrot)return'Zły PIN.'}wejdz(k);return''}
function gosciem(){const d=SKLAD.czytaj();wejdz(d.konta[GOSC]||noweKonto(GOSC,'Gość'))}
function usunKonto(id){const d=SKLAD.czytaj();delete d.konta[id];if(d.ost==id)d.ost=null;SKLAD.pisz();if(konto?.id==id)gosciem()}
/* ---------- migawka gry ---------- */
/* w czasie walki zapisuje się początek fali, poza walką dokładne miejsce */
function migawka(){const s=stan,p=s.pl,w=s.wr.some(e=>e.hp>0)&&s.pkt,b=w?s.pkt:{x:p.x,f:s.fala,po:ETAP,pk:s.pk,hp:p.hp,en:p.en,pok:s.pok,czas:s.czas};
  let im='';try{const c=document.createElement('canvas');c.width=192;c.height=108;const q=c.getContext('2d'),k=max(192/cv.width,108/cv.height);q.drawImage(cv,(192-cv.width*k)/2,(108-cv.height*k)*.8,cv.width*k,cv.height*k);im=c.toDataURL('image/jpeg',.6)}catch{}
  return{v:2,wie:WIE,kiedy:Date.now(),po:b.po,f:b.f,wyb:w?b.f:s.wyb,x:+(+b.x).toFixed(2),pk:[...b.pk],hp:Math.round(b.hp??100),en:Math.round(b.en??100),pok:b.pok??s.pok,czas:Math.round(b.czas??s.czas),im}}
/* zapisy sprzed rozdziałów (v1) pamiętały numer poziomu: pięć pierwszych to dzisiejszy rozdział 1, Most to koniec rozdziału 2 */
const nowszy=z=>{if(z?.v==1){z.v=2;z.po=z.po==5?9:z.po|0;z.wie=z.po>4?[...NAJ]:null}return z};
const poprawny=z=>nowszy(z)&&z.v==2&&ETAPY[z.po]&&(z.wie==null||NAJ.every(k=>z.wie.includes?.(k)))&&Number.isFinite(z.x)&&Number.isFinite(z.f)&&Array.isArray(z.pk);
const moznaZapisac=()=>stan&&konto&&!demo&&stan.pl.hp>0&&!stan.grom&&(tryb=='gra'||tryb=='wybor');
function autozapis(cicho){if(!moznaZapisac()||!konto.ust.auto)return;const z=migawka(),a=konto.auto;if(a&&a.nr!=stan.nr)konto.auto0=a;z.nr=stan.nr;konto.auto=z;rekordy();if(!cicho)dymek(SKLAD.trwale?'Zapisano':'Zapis tylko do zamknięcia karty')}
function rekordy(kon){if(!konto)return;const r=konto.rek;r.poziom=max(r.poziom,ETAP);r.pok=max(r.pok,stan.pok);if(kon){r.ukonczen++;r.czas=r.czas?min(r.czas,Math.round(stan.czas)):Math.round(stan.czas);konto.auto=null}konto.ciosy=[...poznane];konto.rady=Object.keys(RADY).filter(k=>RADY[k][1]);konto.ost=Date.now();SKLAD.pisz()}
function zapiszSlot(i){if(!moznaZapisac())return;const z=migawka();z.nr=stan.nr;konto.sloty[i]=z;rekordy();dymek('Zapisano w miejscu '+(i+1))}
function wczytajZapis(z){if(!poprawny(z)){dymek('Tego zapisu nie da się odczytać');return}audio();zamknijOkna();graj({...z,pk:z.pk.filter(k=>PERKI[k])});dymek('Wczytano')}
let dyT=0;function dymek(t){const d=$('dy');d.textContent=t;d.classList.add('on');clearTimeout(dyT);dyT=setTimeout(()=>d.classList.remove('on'),1700)}
/* ---------- plik zapisu ---------- */
/* strona w Claude nie może pobierać plików, więc tam zapis trafia do schowka, a w oknie zapisu można go wkleić */
const W_CLAUDE=!!globalThis.claude;
async function doPliku(){const k={...konto,pin:null},t=JSON.stringify({gra:'NOCturn',v:1,konto:k});if(W_CLAUDE){try{await navigator.clipboard.writeText(t);dymek('Zapis skopiowany do schowka')}catch{dymek('Nie udało się skopiować')}return}
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'application/json'}));a.download='NOCturn-'+(konto.imie.replace(/[^\p{L}\d_-]+/gu,'_')||'gracz')+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000)}
async function zPliku(f){try{const o=JSON.parse(await f.text()),k=o?.konto;if(o?.gra!='NOCturn'||!k||typeof k.imie!='string')throw 0;const d=SKLAD.czytaj(),b=noweKonto('g'+Date.now().toString(36),k.imie.slice(0,20)),zp=z=>poprawny(z)?{v:2,wie:z.wie||null,kiedy:+z.kiedy||Date.now(),po:z.po,f:z.f,wyb:+z.wyb||0,x:z.x,pk:z.pk.filter(q=>PERKI[q]),hp:clamp(+z.hp||100,1,100),en:clamp(+z.en||0,0,100),pok:+z.pok||0,czas:+z.czas||0,im:/^data:image\/jpeg;base64,[\w+/=]+$/.test(z.im)?z.im:''}:null;
    let n=2,im=b.imie;while(Object.values(d.konta).some(q=>q.imie.toLowerCase()==b.imie.toLowerCase()))b.imie=im.slice(0,16)+' '+n++;b.auto=zp(k.auto);b.auto0=zp(k.auto0);b.sloty=Array.from({length:SLOTY},(_,i)=>zp(k.sloty?.[i]));for(const q in b.rek)b.rek[q]=max(0,+k.rek?.[q]||0);b.rek.poziom=min(b.rek.poziom,ILE-1);b.ust.gleb=clamp(+k.ust?.gleb||1,0,1.6);b.ciosy=LISTA.map(l=>l[0]).filter(c=>k.ciosy?.includes?.(c));b.rady=Object.keys(RADY).filter(c=>k.rady?.includes?.(c));wejdz(b);return''}catch{return'To nie jest plik zapisu NOCturn.'}}
/* ---------- okna ---------- */
const nazwaP=i=>nazwaR(ETAPY[i].r)+', '+(ETAPY[i].j+1)+'. '+(ETAPY[i].m==6?'Dach':POZ[ETAPY[i].m].n||'Ulica'),ileFal=i=>POZ[ETAPY[i].m].fale.length,czasT=s=>floor(s/60)+' min '+String(floor(s%60)).padStart(2,'0')+' s',kiedyT=t=>new Date(t).toLocaleString('pl-PL',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
const el=(t,k,x)=>{const e=document.createElement(t);if(k)e.className=k;if(x!=null)e.textContent=x;return e};
const opisZ=z=>nazwaP(z.po)+(z.f>=ileFal(z.po)?', po walce':', fala '+(z.f+1)+' z '+ileFal(z.po));
function kartaZ(t,z,akcje){const k=el('li',z?'':'pusty'),o=el('div','ob');if(z?.im)o.style.backgroundImage=`url(${z.im})`;const d=el('div','op');d.append(el('small','',t),el('b','',z?opisZ(z):'Puste miejsce'));if(z)d.append(el('span','',kiedyT(z.kiedy)+' · '+czasT(z.czas)+' · wspomnienia: '+z.pk.length));const a=el('div','ak');for(const[n,f,g]of akcje)if(f){const b=el('button',g?'gl':'',n);b.onclick=()=>f(b);a.append(b)}k.append(o,d,a);return k}
const pewne=(n,f)=>b=>{if(b.dataset.p)f();else{b.dataset.p=1;b.textContent=n;setTimeout(()=>{if(b.isConnected){delete b.dataset.p;oknoZapisu(1)}},3500)}};
function oknoZapisu(o=1){if(o&&!konto)gosciem();$('zp').hidden=!o;if(!o){document.activeElement?.blur?.();return}$('op').hidden=$('ko').hidden=$('kt').hidden=true;for(const q in K)K[q]=0;const m=moznaZapisac(),L=$('zl');L.textContent='';
  $('zi').textContent=(konto.id==GOSC?'Grasz jako gość. Załóż konto, żeby każdy gracz miał własne zapisy.':'Gracz: '+konto.imie+'.')+(SKLAD.trwale?'':' Ta przeglądarka nie pozwala zapisywać na stałe, więc zapisz grę do pliku.')+(W_CLAUDE?' Skopiowany zapis możesz tu wkleić (Ctrl+V) na innym urządzeniu.':'')+(m&&stan.wr.some(e=>e.hp>0)?' Trwa walka: zapis pamięta początek tej fali.':'');
  L.append(kartaZ('Autozapis',konto.auto,[['Wczytaj',konto.auto&&(()=>wczytajZapis(konto.auto)),!m]]));if(konto.auto0)L.append(kartaZ('Autozapis z poprzedniej gry',konto.auto0,[['Wczytaj',()=>wczytajZapis(konto.auto0)]]));
  konto.sloty.forEach((z,i)=>L.append(kartaZ('Miejsce '+(i+1),z,[[z?'Nadpisz':'Zapisz',m&&(z?pewne('Na pewno nadpisać?',()=>{zapiszSlot(i);oknoZapisu(1)}):()=>{zapiszSlot(i);oknoZapisu(1)}),!z],['Wczytaj',z&&(()=>wczytajZapis(z))],['Usuń',z&&pewne('Na pewno usunąć?',()=>{konto.sloty[i]=null;SKLAD.pisz();oknoZapisu(1)})]])));
  $('zz').textContent=tryb=='gra'?'Wróć do gry':'Wróć'}
function oknoKont(o=1){$('kt').hidden=!o;if(!o){document.activeElement?.blur?.();return}$('op').hidden=$('ko').hidden=$('zp').hidden=true;for(const q in K)K[q]=0;$('kb2').textContent='';const L=$('kl');L.textContent='';const D=Object.values(SKLAD.czytaj().konta).filter(k=>k.id!=GOSC).sort((a,b)=>b.ost-a.ost);
  for(const k of D){const li=el('li',k==konto?'ten':''),d=el('div','op');d.append(el('b','',k.imie),el('span','',(k==konto?'Zalogowany · ':'')+'najdalej: '+nazwaP(k.rek.poziom)+(k.rek.ukonczen?' · ukończone: '+k.rek.ukonczen+', najszybciej '+czasT(k.rek.czas):'')+(k.pin?' · PIN':'')));const a=el('div','ak');
    if(k!=konto){let p=null;if(k.pin){p=el('input');p.type='password';p.inputMode='numeric';p.autocomplete='off';p.placeholder='PIN';p.maxLength=8;p.setAttribute('aria-label','PIN gracza '+k.imie);a.append(p)}const b=el('button','gl','Zaloguj');b.onclick=async()=>{b.disabled=true;const e=await zaloguj(k.id,p?.value);b.disabled=false;if(e)$('kb2').textContent=e;else{zmienionoKonto()}};if(p)p.onkeydown=e=>{if(e.key=='Enter')b.click()};a.append(b)}
    const u=el('button','','Usuń');u.onclick=()=>{if(u.dataset.p){usunKonto(k.id);oknoKont(1)}else{u.dataset.p=1;u.textContent='Usunąć z zapisami?';setTimeout(()=>{if(u.isConnected){delete u.dataset.p;u.textContent='Usuń'}},3500)}};if(!k.pin||k==konto)a.append(u);li.append(d,a);L.append(li)}
  L.hidden=!D.length;$('kg').hidden=!D.length||konto?.id==GOSC;$('kf').querySelector('h3').textContent=D.length?'Nowy gracz':'Załóż konto gracza';$('ku').hidden=!PIN_OK;$('kw').textContent=tryb=='gra'?'Wróć do gry':'Wróć'}
/* zmiana gracza w trakcie gry wraca na ekran tytułowy, żeby zapis jednego nie trafił do drugiego */
function zmienionoKonto(){oknoKont(0);if(tryb!='wstep')doTytulu();menu();dymek('Cześć, '+konto.imie)}
function zamknijOkna(){$('zp').hidden=$('kt').hidden=true}
function doTytulu(){if(pr){pr=null;VP.pause()}document.body.classList.remove('kino');tryb='wstep';for(const i of['pa','op','wy','ko','zp','kt','rd','ww','kr','vw','pw','kx'])$(i).hidden=true;$('ek').hidden=$('ty').hidden=$('tx').hidden=false;$('ek').style.display='';$('vi').hidden=$('dal').hidden=true;menu()}
function menu(){if(!konto||!$('st'))return;const z=poprawny(konto.auto)?konto.auto:null;$('s0').hidden=!z;$('s0i').textContent=z?opisZ(z):'';$('s1').classList.toggle('gl',!z);$('s2').textContent=bezF?'Zagraj':z?'Nowa gra':'Od razu do walki';$('s3').hidden=!z&&!konto.sloty.some(Boolean);$('s4').textContent=konto.id==GOSC?'Załóż konto':'Gracz: '+konto.imie;$('kk').textContent=konto.id==GOSC?'Konto gracza':'Gracz: '+konto.imie}
let bezF=false;
$('s0').onclick=()=>wczytajZapis(konto.auto);$('s3').onclick=()=>oknoZapisu();$('s4').onclick=$('kk').onclick=()=>oknoKont();$('zb').onclick=()=>oknoZapisu($('zp').hidden);$('zz').onclick=()=>oknoZapisu(0);$('kw').onclick=()=>oknoKont(0);$('zk').onclick=()=>oknoKont();$('ze').onclick=doPliku;
const wczytajPlik=async f=>{const b=await zPliku(f);if(b)dymek(b);else zmienionoKonto()};
$('zf').onchange=e=>{const f=e.target.files[0];e.target.value='';if(f)wczytajPlik(f)};
addEventListener('paste',e=>{if($('zp').hidden)return;const t=e.clipboardData?.getData('text')||'';if(t.trim().startsWith('{')){e.preventDefault();wczytajPlik(new Blob([t]))}});
if(W_CLAUDE)$('ze').textContent='Kopiuj zapis';
$('kg').onclick=()=>{gosciem();zmienionoKonto()};
$('kf').onsubmit=async e=>{e.preventDefault();const b=$('kf').querySelector('button'),nowe=konto?.id==GOSC;b.disabled=true;const w=await zaloz($('kn').value,PIN_OK?$('kp2').value:'');b.disabled=false;$('kb2').textContent=w;if(!w){$('kn').value=$('kp2').value='';if(nowe&&tryb!='wstep'){oknoKont(0);menu();dymek('Cześć, '+konto.imie)}else zmienionoKonto()}};
$('az').onchange=e=>{konto.ust.auto=e.target.checked;SKLAD.pisz()};
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.repeat)return;const k=e.key.toLowerCase(),wPolu=e.target.tagName=='INPUT'&&e.target.type!='range';
  if(k=='escape'&&(!$('zp').hidden||!$('kt').hidden||!$('rd').hidden)){oknoRozdzialow(0);e.stopImmediatePropagation();oknoZapisu(0);oknoKont(0)}else if(k=='p'&&!wPolu&&tryb=='gra'&&$('kt').hidden){e.preventDefault();oknoZapisu($('zp').hidden)}},true);
addEventListener('visibilitychange',()=>{if(document.hidden&&tryb=='gra')autozapis(1)});
/* wywołuje ui.js, gdy ma już swoje przyciski */
function startKont(){$('gl').addEventListener('change',()=>{if(konto){konto.ust.gleb=gleb;SKLAD.pisz()}});$('ci').addEventListener('click',()=>{if(konto){konto.ust.cisza=cisza;SKLAD.pisz()}});
  const d=SKLAD.czytaj(),k=d.konta[d.ost];if(k&&!k.pin)wejdz(k);else gosciem()}   // konto z PIN-em trzeba odblokować

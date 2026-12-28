/* Pad: walka, menu, film i karty rozdziałów bez klawiatury i myszy.
   Pad, który przedstawia się jak Xbox, działa od razu. Inne pady USB dostają zgadnięty układ, a w oknie „Pad” można ustawić każdy przycisk po kolei.
   Zapis przycisku: 'b3' przycisk 3, 'a0-' oś 0 w lewo, 'h9:l' krzyżak podany jako jedna oś (kierunki g p d l). */
const UKLADY={
 xbox:{lewo:['a0-','b14'],prawo:['a0+','b15'],gora:['a1-','b12'],dol:['a1+','b13'],skok:['b0'],unik:['b1'],cios:['b2'],ciezki:['b3'],blok:['b4','b6'],wiazka:['b5','b7'],lista:['b8'],menu:['b9'],spacer:['b10'],uklon:['b11'],plewo:['a2-'],pprawo:['a2+'],pgora:['a3-'],pdol:['a3+']},
 // ten sam pad, gdy przeglądarka nie porządkuje mu przycisków (Firefox na Linuksie): spusty i krzyżak są osiami
 xsurowy:{lewo:['a0-','a6-'],prawo:['a0+','a6+'],gora:['a1-','a7-'],dol:['a1+','a7+'],skok:['b0'],unik:['b1'],cios:['b2'],ciezki:['b3'],blok:['b4','a2+'],wiazka:['b5','a5+'],lista:['b6'],menu:['b7'],spacer:['b9'],uklon:['b10'],plewo:['a3-'],pprawo:['a3+'],pgora:['a4-'],pdol:['a4+']},
 // zwykły pad USB z numerami 1-10
 zwykly:{lewo:['a0-','h9:l'],prawo:['a0+','h9:p'],gora:['a1-','h9:g'],dol:['a1+','h9:d'],skok:['b2'],unik:['b1'],cios:['b3'],ciezki:['b0'],blok:['b4','b6'],wiazka:['b5','b7'],lista:['b8'],menu:['b9'],spacer:['b10'],uklon:['b11']}};
const AKCJE={skok:'Skok, w menu: wybierz',cios:'Cios',ciezki:'Podrzut, w powietrzu zrzut',wiazka:'Wiązka',blok:'Blok',unik:'Unik, w menu: wróć',uklon:'Ukłon',spacer:'Spacer',lista:'Lista ciosów',menu:'Pauza i ustawienia'};
const KROKI=[['lewo','Wychyl w lewo'],['prawo','Wychyl w prawo'],['gora','Wychyl w górę'],['dol','Wychyl w dół'],['skok','Skok'],['cios','Cios'],['ciezki','Podrzut'],['wiazka','Wiązka'],['blok','Blok'],['unik','Unik'],['uklon','Ukłon'],['lista','Lista ciosów'],['menu','Pauza i ustawienia']];
const PX=['A','B','X','Y','LB','RB','LT','RT','Back','Start','L3','R3','↑','↓','←','→'],PS=['✕','○','□','△','L1','R1','L2','R2','Share','Options','L3','R3','↑','↓','←','→'];
const PAD={on:0,nr:-1,p:null,uk:null,wart:{},stan:{},moje:{},zakaz:0,rep:0,repk:'',okno:null,rect:null,ucz:null,blok:0,cicho:0,drg:0,drgv:0};
const pady=()=>{try{const L=[...navigator.getGamepads()].filter(p=>p&&p.connected);PAD.blok=0;return L}catch{PAD.blok=1;return[]}};
const ustP=()=>{const d=SKLAD.czytaj();return d.pad??={uk:{},dz:.18,wib:1}};
const kluczP=p=>p.id+'|'+p.mapping,znany=p=>p.mapping=='standard'||/xbox|x-box|xinput|045e|360/i.test(p.id);
function ukladP(p){const u=ustP().uk[kluczP(p)];return u||(p.mapping=='standard'?UKLADY.xbox:znany(p)?UKLADY.xsurowy:UKLADY.zwykly)}
/* krzyżak jako jedna oś: osiem położeń co 2/7, w spoczynku liczba spoza skali */
function krzyzak(v){const q=(v+1)*3.5,i=Math.round(q);return v>1.05||v<-1.05||abs(q-i)>.12?'':['g','gp','p','pd','d','dl','l','lg'][i]||''}
function wartP(p,t){const n=parseInt(t.slice(1));if(t[0]=='b'){const b=p.buttons[n];return b?max(b.pressed?1:0,b.value||0):0}if(t[0]=='h')return p.axes.length>n&&krzyzak(p.axes[n]).includes(t.at(-1))?1:0;const v=(p.axes[n]||0)*(t.at(-1)=='-'?-1:1),dz=ustP().dz;return v>1.05?0:clamp((v-dz)/(.96-dz),0,1)}
/* jak nazywa się przycisk na tym padzie */
function nazwaT(t,p=PAD.p){if(!t)return'brak';const n=parseInt(t.slice(1));if(t[0]=='b'){if(!p||p.mapping=='standard')return(/sony|054c|dualshock|dualsense|playstation/i.test(p?.id||'')?PS:PX)[n]||'nr '+(n+1);if(znany(p))return['A','B','X','Y','LB','RB','Back','Start','Guide','L3','R3'][n]||'nr '+(n+1);return'nr '+(n+1)}if(p&&znany(p)&&p.mapping!='standard'&&(n==2||n==5))return n==2?'LT':'RT';return t[0]=='h'?'krzyżak':'gałka'}
const nazwaA=a=>nazwaT((PAD.uk||UKLADY.xbox)[a]?.[0]);
const klawP=t=>t.replace('P L','I').split(' ').map(k=>k[0]=='.'?`<kbd class="n">${k.slice(1).replaceAll('_',' ')}</kbd>`:`<kbd>${nazwaA({J:'cios',U:'ciezki',K:'wiazka',L:'blok',W:'skok',I:'unik'}[k])}</kbd>`).join('');
/* ---------- podpowiedzi: pad albo klawiatura, zależnie od tego, czego gracz właśnie używa ---------- */
function padem(o){if(PAD.on==o)return;PAD.on=o;document.body.classList.toggle('pad',!!o);if(o)stopka();if(!$('ko').hidden)lista(true);fit()}
function stopka(){const s=[['Gałka','bieg, lekko: spacer'],[nazwaA('skok'),'skok, salto'],[nazwaA('cios'),'cios'],[nazwaA('ciezki'),'podrzut, w powietrzu zrzut'],[nazwaA('wiazka'),'wiązka'],[nazwaA('blok'),'blok'],[nazwaA('unik'),'unik'],[nazwaA('uklon'),'ukłon'],[nazwaA('lista'),'lista kombinacji'],[nazwaA('menu'),'pauza']],f=$('fp');f.textContent='';for(const[a,b]of s){const e=el('span');e.append(el('b','',a),' '+b);f.append(e)}}
addEventListener('pointerdown',()=>{padem(0);dzwiekWroc()},true);addEventListener('keydown',e=>{if(e.isTrusted)padem(0);dzwiekWroc()},true);let myX=0,myY=0;addEventListener('pointermove',e=>{if(abs(e.screenX-myX)+abs(e.screenY-myY)>6&&(myX||myY)&&PAD.on)padem(0);myX=e.screenX;myY=e.screenY});
/* część przeglądarek włącza dźwięk dopiero po kliknięciu albo klawiszu; pad im nie wystarcza */
function dzwiekWroc(){if(ac?.state=='suspended')ac.resume().catch(()=>{});if(tryb=='film'&&$('vi').muted&&!cisza)$('vi').muted=false}
function dzwiekPad(){if(!ac||cisza)return;if(ac.state=='suspended'){ac.resume().catch(()=>{});if(!PAD.cicho){PAD.cicho=1;setTimeout(()=>{if(ac.state=='suspended')dymek('Kliknij raz myszą, żeby włączyć dźwięk')},900)}}}
/* ---------- wibracje ---------- */
function drgaj(v){const a=PAD.p?.vibrationActuator,w=ustP().wib,t=performance.now();if(!PAD.on||!a?.playEffect||!w||t<PAD.drg&&v<=PAD.drgv)return;const ms=70+v*13;PAD.drg=t+ms*.6;PAD.drgv=v;a.playEffect('dual-rumble',{duration:ms,strongMagnitude:min(1,v/16)*w,weakMagnitude:min(1,v/8)*w*.8}).catch(()=>{})}
/* ---------- odczyt co klatkę ---------- */
addEventListener('gamepadconnected',e=>{const p=e.gamepad;$('s6').hidden=false;dymek(znany(p)||ustP().uk[kluczP(p)]?'Pad podłączony':'Pad podłączony. Sprawdź przyciski w oknie „Pad”');if(!$('pw').hidden)oknoPada(1)});
addEventListener('gamepaddisconnected',e=>{if(e.gamepad.index!=PAD.nr)return;pusczWszystko();PAD.nr=-1;PAD.p=null;if(PAD.ucz)koniecUczenia();if(!$('pw').hidden)oknoPada(1);if(PAD.on&&tryb=='gra'&&!oknoP()){$('bo').click();dymek('Pad odłączony. Gra czeka')}});
function pusczWszystko(){for(const q in PAD.moje)if(PAD.moje[q]){PAD.moje[q]=0;pusc(q)}PAD.stan={};K.an=0}
function padKrok(d){const L=pady();if(!L.length){if(PAD.p){pusczWszystko();PAD.p=null;PAD.nr=-1}return}
  // gra słucha pada, na którym ostatnio coś naciśnięto
  let p=L.find(q=>q.index==PAD.nr);const inny=L.find(q=>q!=p&&q.buttons.some(b=>b.pressed));if(inny||!p)p=inny||L[0];if(p.index!=PAD.nr){pusczWszystko();PAD.nr=p.index;if(PAD.on)padem(0)}PAD.p=p;
  if(PAD.ucz){uczenie(d);return}
  const U=PAD.uk=ukladP(p),w=PAD.wart={},s=PAD.stan,nowe={};for(const a in U){w[a]=max(0,...U[a].map(t=>wartP(p,t)));const b=w[a]>(s[a]?.32:.5);if(b&&!s[a])nowe[a]=1;s[a]=b}
  const ruch=Object.keys(nowe).length||w.lewo>.3||w.prawo>.3;if(ruch){if(!PAD.on)padem(1);if(Object.keys(nowe).length)dzwiekPad()}
  if(!$('pw').hidden)podgladPada();
  const o=oknoP();if(o||tryb!='gra'){if(PAD.moje.l||PAD.moje.p||PAD.moje.b||PAD.moje.d||PAD.moje.ciezki){const t={...s};pusczWszystko();PAD.stan=t}}
  if(o)menuPada(o,nowe,w,d);
  else{PAD.okno=null;if(tryb=='gra')graPada(nowe,w);else if(tryb=='film'){if(nowe.skok||nowe.menu||nowe.unik)$('dal').click()}else if(tryb=='karta'){if(nowe.skok||nowe.menu){if(!$('vw').hidden)wjazd.pomin?.();else if(KA&&KA.t>.6)KA.t=9}}else if(tryb=='przejscie'&&nowe.menu&&pr)pr.pomin=1}}
/* ---------- walka ---------- */
function graPada(nowe,w){const m=PAD.moje,s=PAD.stan,p=stan.pl,trz=(q,v)=>{if(v){if(!m[q]){m[q]=1;idle=0;if(demo){demo=0;for(const k in K)K[k]=0}}if(q in K)K[q]=1;else if(q=='ciezki')K.u=1}else if(m[q]){m[q]=0;pusc(q)}};
  if(nowe.menu){pusczWszystko();$('bo').click();return}if(nowe.lista){pusczWszystko();lista(true);return}
  const boczny=(nowe.pprawo?1:0)-(nowe.plewo?1:0),x=boczny||w.prawo-w.lewo,a=abs(x),unik=nowe.unik||boczny||p.buf=='unik',blok=s.blok&&!unik;
  // lekkie wychylenie to spacer, mocniejsze to bieg tym szybszy, im dalej; w bloku stoi w miejscu
  const kier=a>.05&&!blok&&w.dol<.8+a?sign(x):0;PAD.chod=a<(PAD.chod?.62:.5);trz('l',kier<0);trz('p',kier>0);trz('s',!!kier&&(PAD.chod||s.spacer));K.an=kier?clamp(.55+(a-.5)*1.1,.55,1):0;trz('d',w.dol>.62&&w.dol>a);if(nowe.dol)K.dn=1;trz('b',!!s.blok);if(blok&&a>.5&&!WALKA(p))p.f=sign(x);
  trz('ciezki',!!s.ciezki);for(const k of['skok','cios','ciezki','wiazka','uklon'])if(nowe[k])bufor(k);if(nowe.unik||boczny)bufor('unik');if(kier||s.blok||Object.keys(nowe).length)idle=0}
/* ---------- menu ---------- */
const OKNA=['kx','pw','kt','zp','rd','ww','ko','wy','pa','op'],WYJSCIE={kx:()=>klawiatura(null),pw:()=>oknoPada(0),kt:()=>oknoKont(0),zp:()=>oknoZapisu(0),rd:()=>oknoRozdzialow(0),ko:()=>lista(false),op:()=>$('bo').click()};
const oknoP=()=>{const i=OKNA.find(i=>!$(i).hidden);return i?$(i):tryb=='wstep'&&!$('st').hidden&&!$('ek').hidden?$('tx'):null};
const cele=o=>[...o.querySelectorAll('button,input')].filter(e=>!e.disabled&&e.getClientRects().length);
function skupP(e){if(!e)return;e.focus({preventScroll:true});e.scrollIntoView({block:'nearest'});PAD.rect=e.getBoundingClientRect()}
const odl=(a,b)=>Math.hypot((a.left+a.right-b.left-b.right)/2,(a.top+a.bottom-b.top-b.bottom)/2);
function menuPada(o,nowe,w,d){const C=cele(o);let f=document.activeElement;const t=performance.now();
  if(PAD.okno!=o){PAD.okno=o;PAD.zakaz=t+(o.id=='wy'||o.id=='ww'||o.id=='pa'?650:180);if(!PAD.on)return;PAD.rect=null;if(PAD.wroc&&o.contains(PAD.wroc)){skupP(PAD.wroc);f=PAD.wroc}PAD.wroc=null}
  if(!PAD.on)return;
  // lista mogła się przerysować: wróć w to samo miejsce
  if(!C.includes(f)){f=PAD.rect?C.slice().sort((a,b)=>odl(a.getBoundingClientRect(),PAD.rect)-odl(b.getBoundingClientRect(),PAD.rect))[0]:C.find(e=>e.classList.contains('gl'))||C[0];if(o.id=='ko')o.focus?.();skupP(f)}
  const s=PAD.stan,k=['lewo','prawo','gora','dol'].filter(q=>s[q]).sort((a,b)=>w[b]-w[a])[0]||'';let idz='';if(k!=PAD.repk){PAD.repk=k;PAD.rep=.36;idz=k}else if(k&&(PAD.rep-=d)<=0){PAD.rep=.12;idz=k}
  if(idz&&f){const px=idz=='lewo'||idz=='prawo',z=idz=='prawo'||idz=='dol'?1:-1;if(px&&f.type=='range'){const st=+f.step||1;f.value=+f.value+z*st*max(1,Math.round((f.max-f.min)/st/20));f.dispatchEvent(new Event('input',{bubbles:true}));f.dispatchEvent(new Event('change',{bubbles:true}))}
    else{const a=f.getBoundingClientRect();let b=null,bv=1e9;for(const e of C){if(e==f)continue;const r=e.getBoundingClientRect(),g=px?(z>0?r.left-a.right:a.left-r.right):(z>0?r.top-a.bottom:a.top-r.bottom),przek=px?max(0,r.top-a.bottom,a.top-r.bottom):max(0,r.left-a.right,a.left-r.right),sr=px?abs(r.top+r.bottom-a.top-a.bottom)/2:abs(r.left+r.right-a.left-a.right)/2;if(g<-6)continue;const v=max(0,g)+przek*3+sr*.35;if(v<bv){bv=v;b=e}}
      if(b)skupP(b);else if(!px)o.scrollBy({top:z*140,behavior:RM?'auto':'smooth'})}}
  if(w.pgora>.2||w.pdol>.2)o.scrollTop+=(w.pdol-w.pgora)*1100*d;
  if(t<PAD.zakaz)return;
  if(nowe.skok&&f){PAD.rect=f.getBoundingClientRect();if(f.type=='file')dymek('Plik wybierz myszą');else if(f.type=='text'||f.type=='password')klawiatura(f);else if(f.type!='range')f.click()}
  else if(nowe.cios&&o.id=='kx')znakP('⌫');else if(nowe.unik||nowe.menu){PAD.rect=null;WYJSCIE[o.id]?.()}}
/* ---------- klawiatura ekranowa: nazwa gracza i PIN ---------- */
let KX=null;
function klawiatura(pole){const o=$('kx');if(!pole){o.hidden=true;const p=KX;KX=null;PAD.okno=null;PAD.wroc=p;return}KX=pole;const cyfry=pole.inputMode=='numeric',L=$('kxl');L.textContent='';
  for(const r of cyfry?['123','456','789','0']:['1234567890','qwertyuiop','asdfghjkl','zxcvbnm','ąćęłńóśźż']){const q=el('div','rz');for(const z of r){const b=el('button','',z);b.onclick=()=>znakP(z);q.append(b)}L.append(q)}
  const q=el('div','rz');for(const[n,z,g]of[...(cyfry?[]:[['Spacja',' ']]),['Usuń','⌫'],['Gotowe','ok','gl']]){const b=el('button',g||'',n);b.onclick=()=>znakP(z);q.append(b)}L.append(q);o.hidden=false;znakP('')}
function znakP(z){if(!KX)return;if(z=='ok'){klawiatura(null);return}let v=KX.value;const duza=!v||v.at(-1)==' ';if(z=='⌫')v=v.slice(0,-1);else if(z)v=(v+(duza?z.toLocaleUpperCase('pl'):z)).slice(0,KX.maxLength>0?KX.maxLength:99);KX.value=v;$('kxv').textContent=(KX.type=='password'?'•'.repeat(v.length):v)+'_';const d2=!v||v.at(-1)==' ';for(const b of $('kxl').querySelectorAll('button'))if(b.textContent.length==1)b.textContent=d2?b.textContent.toLocaleUpperCase('pl'):b.textContent.toLocaleLowerCase('pl')}
/* ---------- okno „Pad” ---------- */
function oknoPada(o=1){$('pw').hidden=!o;if(!o){koniecUczenia();document.activeElement?.blur?.();return}$('op').hidden=true;for(const q in K)K[q]=0;const L=pady(),p=PAD.p||L[0],u=ustP();$('pwd').value=u.dz;$('pwv').value=u.wib;
  $('pwi').textContent=PAD.blok?'Ta strona nie dostała od przeglądarki zgody na pad. Otwórz grę w osobnej karcie.':!p?'Nie widzę pada. Podłącz go do USB i naciśnij na nim dowolny przycisk.':(znany(p)?'Pad typu Xbox':'Pad USB')+': '+p.id.replace(/\s*\((standard|vendor|xinput).*$/i,'').slice(0,60)+(u.uk[kluczP(p)]?'. Działa twój układ przycisków.':znany(p)?'. Naciskaj przyciski, żeby je sprawdzić.':'. Jeśli przyciski się nie zgadzają, ustaw je po kolei. Zajmie to pół minuty.');
  $('pwt').hidden=!p;$('pwo').hidden=!p;$('pwr').hidden=!p||!u.uk[kluczP(p)];$('pww').hidden=$('pwb').hidden=!p?.vibrationActuator;if(!p)return;PAD.uk=ukladP(p);const T=$('pwl');T.textContent='';for(const a in AKCJE){const li=el('li');li.dataset.a=a;const naz=[...new Set((PAD.uk[a]||[]).map(t=>nazwaT(t,p)))];li.append(el('span','',AKCJE[a]),el('b','',naz.join(' lub ')||'brak'));T.append(li)}if(PAD.on)stopka()}
function podgladPada(){const w=PAD.wart;for(const li of $('pwl').children)li.classList.toggle('on',!!PAD.stan[li.dataset.a]);const c=$('pwg').querySelectorAll('.k');c[0].setAttribute('transform',`translate(${((w.prawo||0)-(w.lewo||0))*22} ${((w.dol||0)-(w.gora||0))*22})`);c[1].setAttribute('transform',`translate(${((w.pprawo||0)-(w.plewo||0))*22} ${((w.pdol||0)-(w.pgora||0))*22})`)}
/* ustawianie po kolei: gra prosi o ruch albo przycisk i zapamiętuje, co się zmieniło */
function uczP(){if(!PAD.p)return;PAD.ucz={i:0,t:0,sp:null,czek:1,n:{}};$('pwk').hidden=false;$('pwt').hidden=$('pwz').hidden=true;krokUcz()}
function krokUcz(){const u=PAD.ucz,[k,n]=KROKI[u.i];$('pwn').textContent=(u.i<4?'':'Naciśnij: ')+n;$('pwp').textContent=(u.i+1)+' z '+KROKI.length;u.t=0;u.czek=1}
function koniecUczenia(){PAD.ucz=null;PAD.stan={};$('pwk').hidden=true;$('pwz').hidden=false;if(!$('pw').hidden)$('pwt').hidden=!PAD.p}
function uczenie(d){const u=PAD.ucz,p=PAD.p,wc=p.buttons.map(b=>b.pressed||b.value>.5);if(!PAD.on)padem(1);
  // na początku i po każdym przycisku czekamy, aż wszystko wróci do spoczynku
  if(u.czek){const cisz=!wc.some(Boolean)&&(!u.sp||p.axes.every((v,i)=>abs(v-u.sp[i])<.35||abs(v)>1.05));if(cisz&&(u.t+=d)>.18){u.sp??=[...p.axes];u.czek=0;u.t=0}return}
  if((u.t+=d)>12){nastepnyUcz();return}$('pwc').style.width=100-u.t/12*100+'%';
  let t='';const b=wc.indexOf(true);if(b>=0)t='b'+b;else p.axes.forEach((v,i)=>{if(t)return;const s=u.sp[i];if((s>1.05||s<-1.05||i>=8&&s==0)&&krzyzak(v).length==1&&abs(v-s)>.1)t='h'+i+':'+krzyzak(v);else if(abs(s)<=1.05&&abs(v)<=1.05&&abs(v-s)>.6)t='a'+i+(v>s?'+':'-')});if(!t)return;
  if(Object.values(u.n).flat().includes(t)){$('pwp').textContent='Ten już jest zajęty. Wybierz inny.';u.czek=1;return}u.n[KROKI[u.i][0]]=[t];ton(520,780,.09,.12);nastepnyUcz()}
function nastepnyUcz(){const u=PAD.ucz;if(!u)return;if(++u.i<KROKI.length){krokUcz();return}
  // pominięte kroki zostają po staremu, o ile ich przycisk nie dostał nowej roli
  const stary=ukladP(PAD.p),zaj=Object.values(u.n).flat(),n={};for(const a in{...stary,...u.n})n[a]=u.n[a]?[...u.n[a],...(['lewo','prawo','gora','dol'].includes(a)?stary[a]||[]:[]).filter(t=>!zaj.includes(t))]:(stary[a]||[]).filter(t=>!zaj.includes(t));
  ustP().uk[kluczP(PAD.p)]=n;SKLAD.pisz();koniecUczenia();oknoPada(1);PAD.okno=null;PAD.zakaz=performance.now()+500;dymek('Przyciski zapisane')}
$('s6').onclick=$('pq').onclick=()=>oknoPada(1);$('pwx').onclick=()=>oknoPada(0);$('pwo').onclick=uczP;$('pwm').onclick=nastepnyUcz;$('pwe').onclick=()=>{koniecUczenia();oknoPada(1)};$('pwr').onclick=()=>{delete ustP().uk[kluczP(PAD.p)];SKLAD.pisz();oknoPada(1)};
$('pwd').oninput=e=>{ustP().dz=+e.target.value;SKLAD.pisz()};$('pwv').oninput=e=>{ustP().wib=+e.target.value;SKLAD.pisz()};$('pwb').onclick=()=>{PAD.drg=0;drgaj(16)};$('oz').onclick=()=>oknoZapisu(1);$('oc').onclick=()=>lista(true);
addEventListener('keydown',e=>{if(e.key!='Escape'||e.repeat||$('pw').hidden&&$('kx').hidden)return;e.stopImmediatePropagation();if(!$('kx').hidden)klawiatura(null);else if(PAD.ucz)$('pwe').click();else oknoPada(0)},true);
if(pady().length)$('s6').hidden=false;

/* sterowanie, ekrany i pętla */
function fit(){const m=cv.parentElement,w=m.clientWidth,h=m.clientHeight;if(!w||!h)return;const d=min(devicePixelRatio||1,2,1.35*1920/w);cv.width=w*d;cv.height=h*d;H=H0;S=cv.height/H;W=cv.width/S;if(stan)rysuj()}
addEventListener('resize',fit);
const TA={a:'l',arrowleft:'l',d:'p',arrowright:'p',s:'d',arrowdown:'d',w:'skok',arrowup:'skok',' ':'skok',j:'cios',u:'ciezki',k:'wiazka',l:'b',i:'unik',t:'uklon',shift:'s'};
function wcisk(k){idle=0;if(demo){demo=0;for(const q in K)K[q]=0}if(k=='ciezki')K.u=1;if(k=='s'){K.s=1;return}if(k=='l'||k=='p'||k=='d'){K[k]=1;if(k=='d')K.dn=1}else if(k=='b'){K.b=1;if(K.l||K.p)bufor('unik')}else bufor(k)}
function pusc(k){if(k=='ciezki')K.u=0;if(k in K)K[k]=0}
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||tryb!='gra'||!$('ko').hidden)return;const k=TA[e.key.toLowerCase()];if(!k||e.target.tagName=='INPUT'||e.target.tagName=='BUTTON'&&e.key==' ')return;e.preventDefault();if(!e.repeat){audio();wcisk(k)}});
addEventListener('keyup',e=>{const k=TA[e.key.toLowerCase()];if(k)pusc(k)});
addEventListener('blur',()=>{for(const q in K)K[q]=0});
for(const b of document.querySelectorAll('#dot button')){const k=b.dataset.k,z=()=>{b.classList.remove('on');pusc(k)};b.onpointerdown=e=>{e.preventDefault();b.classList.add('on');if(tryb=='gra')wcisk(k)};b.onpointerup=b.onpointercancel=b.onpointerleave=z;b.oncontextmenu=e=>e.preventDefault()}
/* ---------- wspomnienia i lista kombinacji ---------- */
const IK={dlugie:'<path d="M8 40 40 8M14 28l6 6"/><path class="c" d="M30 8h10v10"/>',lancuch:'<path class="c" d="M4 26 14 16l6 12 10-16 6 12 8-8"/><path d="M8 38h6M21 38h6M34 38h6"/>',finisz:'<path d="M24 6v28M14 16h20"/><path class="c" d="M10 40h28"/>',kat:'<path d="M12 8v32"/><path class="c" d="M12 10c14-4 24 2 26 14-10-4-18-2-26 4"/>',
 powidok:'<path d="M30 14v16l-6 12M30 30l8 10M30 18l8 8"/><circle cx="30" cy="8" r="4"/><path class="c" d="M16 14v16l-6 12M16 30l4 8"/><circle class="c" cx="16" cy="8" r="4"/>',skok3:'<path d="M10 40l14-10 14 10M10 28l14-10 14 10"/><path class="c" d="M10 16 24 6l14 10"/>',refleks:'<circle cx="24" cy="26" r="16"/><path class="c" d="M24 14v12l8 6"/><path d="M19 4h10"/>',grom:'<path d="M27 4 15 22h12l-8 16"/><path class="c" d="M4 42h40"/>',
 lustro:'<path d="M24 6v36"/><path class="c" d="M4 14l14 10L4 34"/><path d="M30 24h14M38 18l6 6-6 6"/>',glod:'<path d="M24 42C8 30 6 20 12 13c5-5 10-2 12 3 2-5 7-8 12-3 6 7 4 17-12 29z"/><path class="c" d="M16 25h5l3-6 3 10 2-4h4"/>',wiazka2:'<path class="c" d="M4 24h40M12 16l-8 8 8 8M36 16l8 8-8 8"/><path d="M24 10v6M24 32v6"/>',skora:'<path d="M24 5 40 11v12c0 10-7 16-16 20C15 39 8 33 8 23V11z"/><path class="c" d="M17 24l5 5 9-10"/>'},
 ikona=k=>`<svg viewBox="0 0 48 48" aria-hidden="true">${IK[k]}</svg>`,DOTYK=matchMedia('(pointer:coarse)').matches,
 KL={J:'Cios',U:'Podrzut',K:'Wiązka',L:'Blok',W:'Skok',P:'Kierunek'},klaw=t=>t.split(' ').map(k=>k[0]=='.'?`<kbd class="n">${k.slice(1).replaceAll('_',' ')}</kbd>`:`<kbd>${k=='P'?(DOTYK?'Kierunek':'A / D'):DOTYK?KL[k]:k}</kbd>`).join(''),
 LISTA=[['sierpowe','Sierpowe','J J J J','Cztery ciosy, ostatni odrzuca.'],['seria','Seria','J J .pauza J','Cztery szybkie ciosy pod rząd.'],['wir','Wir ostrzy','J J U','Piruet, który tnie po obu stronach.'],['kop','Kop okrężny','J J K','Wyrzuca wroga prosto w pozostałych.'],['gilotyna','Gilotyna','J J J U','Wyskok i uderzenie w ziemię z falą.'],['nawalnica','Nawałnica','J J J K','Seria zakończona wiązką.'],
  ['sruba','Śruba','P L .potem J','Kop z obrotem prosto z przewrotu.'],['riposta','Riposta','L .w_ostatniej_chwili J','Po idealnym bloku: najmocniejsze pchnięcie.'],['taniec','Taniec w powietrzu','U .przytrzymaj J J J','Lecisz za wrogiem i strącasz go na ziemię.'],['igly','Deszcz iskier','.w_powietrzu J J K','Trzy wiązki w ziemię przed tobą.'],['zrzut','Zrzut','.w_powietrzu U','Spadasz ostrzami w dół.'],['egzekucja','Egzekucja','U .przy_słabym_wrogu','Kończy wroga z niebieskim znakiem.']];
let wyT=0;
function wybor(){const s=stan,S3=['o','r','e'].map(q=>Object.keys(PERKI).filter(k=>PERKI[k][0]==q&&!ma(k))).filter(l=>l.length).map(l=>l[floor(random()*l.length)]);if(!S3.length){s.pl.hp=min(100,s.pl.hp+45);napis(s.pl.x,s.pl.z+2.45,'Wracają siły',CJ);return}if(demo){bierz(S3[floor(random()*S3.length)]);return}
  tryb='wybor';wyT=performance.now();for(const q in K)K[q]=0;s.pl.buf=null;s.oferta=S3;$('ka').innerHTML=S3.map((k,i)=>`<button data-p="${k}">${ikona(k)}<b>${PERKI[k][1]}</b><span>${PERKI[k][2]}</span>${DOTYK?'':`<small>Klawisz ${i+1}</small>`}</button>`).join('');for(const b of $('ka').children)b.onclick=()=>wez(b.dataset.p);$('op').hidden=$('ko').hidden=true;$('wy').hidden=false;$('wy').tabIndex=-1;$('wy').focus()}
function wez(k){if(tryb!='wybor'||performance.now()-wyT<350)return;$('wy').hidden=true;tryb='gra';bierz(k);document.activeElement?.blur?.()}
function bierz(k){const s=stan,p=s.pl;s.pk.push(k);p.hp=min(100,p.hp+15);p.en=100;napis(p.x,p.z+2.5,PERKI[k][1],CJ);s.bl.push({x:p.x,z:p.z+1,r:300,c:CY,t:0,a:0,k:1});ton(330,660,.35,.16);ton(495,990,.45,.1);perki()}
function perki(){$('pk').innerHTML=stan.pk.map(ikona).join('')}
function lista(o){if(o&&tryb!='gra')return;$('ko').hidden=!o;$('kb').setAttribute('aria-expanded',o);if(o){$('op').hidden=true;for(const q in K)K[q]=0;$('ks').innerHTML=LISTA.map(([k,n,w,t])=>`<li${poznane.has(k)?' class="ok"':''}><b>${n}</b><div>${klaw(w)}</div><span>${t}</span></li>`).join('');$('kp').innerHTML=stan.pk.map(k=>`<div>${ikona(k)}<span><b>${PERKI[k][1]}</b>${PERKI[k][2]}</span></div>`).join('');$('ko').scrollTop=0;$('kz').focus({preventScroll:true})}else document.activeElement?.blur?.()}
$('kb').onclick=()=>lista($('ko').hidden);$('kz').onclick=()=>lista(false);
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.repeat)return;const k=e.key.toLowerCase();
  if(tryb=='wybor'){const B=[...$('ka').children],i=B.indexOf(document.activeElement);if('123'.includes(k)&&B[+k-1]){e.preventDefault();wez(B[+k-1].dataset.p)}else if(k=='arrowright'||k=='arrowdown'||k=='d'){e.preventDefault();B[(i+1)%B.length].focus()}else if(k=='arrowleft'||k=='arrowup'||k=='a'){e.preventDefault();B[(i<1?B.length:i)-1].focus()}else if(k==' ')e.preventDefault()}
  else if(tryb=='gra'){if(k=='c'){e.preventDefault();lista($('ko').hidden)}else if(k=='escape'){if(!$('ko').hidden)lista(false);else $('op').hidden=true}}});
let idle=0,ost=0,odkad=null;
/* ---------- przejście na prostopadłą ulicę ---------- */
let pr=null;const VP=$('vp'),trzymane=new Set,KAMERA=1.494,NAST=()=>POZ[POZ.indexOf(PO)+1];
/* każde przejście ma własne ujęcie; plik kolejnego wczytuje się w trakcie poziomu */
function ujecie(){const f=NAST()?.wej.film;if(!f||VP.dataset.f==f)return;VP.dataset.f=f;VP.dataset.g='';VP.src=f;VP.load()}
addEventListener('keydown',e=>{const k=TA[e.key.toLowerCase()];if(k)trzymane.add(k);if(pr&&!e.repeat&&e.key=='Escape')pr.pomin=1});addEventListener('keyup',e=>trzymane.delete(TA[e.key.toLowerCase()]));addEventListener('blur',()=>trzymane.clear());
VP.onloadeddata=()=>{if(!VP.dataset.g&&!pr){VP.dataset.g=1;const p=VP.play();p?.then(()=>{if(!pr){VP.pause();VP.currentTime=0}}).catch(()=>{})}};
function przejscie(){tryb='przejscie';pr={we:NAST().wej,wo:0,t:0,al:0,czek:0,film:!RM&&!VP.error&&VP.readyState>1,kr:0};document.body.classList.add('kino');$('op').hidden=$('ko').hidden=true;if(pr.film){VP.currentTime=0;VP.play().catch(()=>{pr.film=0})}
  if(ac){sz(180,2600,1.5,.35,.6);setTimeout(()=>{sz(2600,240,1.6,.4,.5);ton(52,38,2.4,.5);sz(140,90,2.6,.9,.8)},900)}}
/* nowa ulica: bohater jest już w biegu, w tej samej fazie kroku co na końcu ujęcia; zdrowie, wspomnienia i styl zostają */
function druga(reszta){const a=stan,n=nowy(),p=n.pl,po=POZ.indexOf(PO)+1;poziom(po);const we=PO.wej;p.hp=min(100,a.pl.hp+20);p.en=a.pl.en;for(const k of['pk','pok','czas','styl'])n[k]=a[k];n.auto={po:.5};n.kino=1;n.pkt={x:we.x+1,f:0,pk:[...a.pk],po};const v=4.95,c=dl('bieg');p.f=1;gra(p,'bieg');p.vx=v;
  for(let i=70;i>=0;i--){p.x=we.x-v*(reszta+i/60);p.t=we.faza-1.3027*(reszta+i/60)+c*9;p.c.krok(p,1/60)}n.kx=p.x+KAMERA;n.cel='Idź w prawo';stan=n;perki();hud();$('nz').textContent=PO.n;setTimeout(()=>$('nz').classList.add('on'),150);setTimeout(()=>$('nz').classList.remove('on'),2700);document.body.classList.remove('kino')}
function rysujFilm(al){const sk=max(1,W/(H*2)),w=H*2*sk,h=H*sk;g.setTransform(S,0,0,S,0,0);g.globalAlpha=al;g.drawImage(VP,(W-w)/2,(H-h)*.82,w,h);g.globalAlpha=1}
function petlaPrz(d){pr.t+=d;const s=stan;
  if(!pr.film){   // ograniczony ruch albo brak pliku: spokojne ściemnienie
    krok(d);rysuj();const u=pr.t/.55;g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(0,0,0,${clamp(u<1?u:2-u,0,1)})`;g.fillRect(0,0,cv.width,cv.height);if(u>=1&&!pr.dr){pr.dr=1;druga(0)}if(u>=2)koniecPrz();return}
  const t=VP.currentTime,D=VP.duration||5.27,z=D-t;okno=.24;while(pr.we.kroki[pr.kr]<t){pr.kr++;DZ.krok()}while(pr.we.wol[pr.wo]<t){pr.wo++;sz(1800,500,.25,.4,.6)}
  if(!pr.dr){if(t<=0&&(pr.czek+=d)>1.2){pr.film=0;pr.t=0;return}if(t>0)pr.al=min(1,pr.al+d/.2);if(pr.al<1){krok(d);rysuj()}if(pr.al>0){rysujFilm(pr.al);pada()}if(z<okno||VP.ended||pr.pomin){pr.dr=1;pr.al=1;druga(pr.pomin?0:max(0,z))}}
  else{krok(d);pr.al-=d/(okno-.04);rysuj();if(pr.al>0)rysujFilm(max(0,pr.al));else koniecPrz()}}
function koniecPrz(){pr=null;tryb='gra';VP.pause();ujecie();hud()}
function wejscie(){const s=stan;s.auto=null;for(const k of trzymane)if(k in K&&k!='u')K[k]=1;for(const b of document.querySelectorAll('#dot .on'))if(b.dataset.k in K)K[b.dataset.k]=1}
let skad=0;function graj(od){const pk=od&&od!='p'&&stan?.pkt;if(pr){pr=null;VP.pause()}document.body.classList.remove('kino');$('nz').classList.remove('on');poziom(pk?pk.po|0:od=='p'?skad:0);ujecie();stan=nowy();if(pk){stan.pl.x=clamp(pk.x-1.5,2,60);stan.kx=stan.pl.x;stan.fala=stan.wyb=pk.f;stan.pk=[...pk.pk];stan.pkt=pk}for(const q in K)K[q]=0;tryb='gra';$('pa').hidden=$('ek').hidden=$('op').hidden=$('wy').hidden=$('ko').hidden=true;perki();$('ek').style.display='none';$('bo').setAttribute('aria-expanded','false');fit();hud();document.activeElement?.blur?.()}
function panel(h,p,b,nowa){if(tryb!='gra')return;tryb='panel';$('ph').textContent=h;$('pp').textContent=p;$('pb').textContent=b;$('pa').hidden=false;$('pb').onclick=()=>graj(!nowa);$('pb').focus()}
function film(){tryb='film';const v=$('vi');$('ek').style.display='';$('ek').hidden=false;$('ty').hidden=$('tx').hidden=true;v.hidden=$('dal').hidden=false;v.muted=cisza;v.volume=.8;v.currentTime=0;if(ac)gl.gain.value=0;v.play().catch(()=>{v.muted=true;v.play().catch(poFilmie)});$('dal').focus()}
function poFilmie(){if(tryb!='film')return;$('vi').pause();$('vi').hidden=$('dal').hidden=true;if(ac)gl.gain.value=cisza?0:.5;graj()}
$('vi').onended=$('dal').onclick=poFilmie;$('s1').onclick=()=>{audio();film()};$('s2').onclick=()=>{audio();graj()};
$('bo').onclick=()=>{const o=$('op');o.hidden=!o.hidden;$('ko').hidden=true;$('bo').setAttribute('aria-expanded',!o.hidden);if(o.hidden)$('bo').blur()};
$('gl').oninput=e=>{gleb=+e.target.value;idle=0};$('ci').onclick=e=>{cisza=!cisza;if(ac)gl.gain.value=cisza?0:.5;e.target.textContent=cisza?'Włącz dźwięk':'Wycisz dźwięk'};$('fi').onclick=()=>{$('op').hidden=true;film()};$('od').onclick=()=>graj();document.querySelectorAll('#pz button').forEach((b,i)=>b.onclick=()=>{const pk=stan?.pk||[];skad=i;graj('p');stan.pk=[...pk];perki();stan.pkt={x:54,f:FALE.length,pk:[...pk],po:i};stan.fala=stan.wyb=FALE.length;stan.pl.x=stan.kx=VP.readyState>1?52:47});
function petla(t){const d=min(.05,(t-ost)/1000||0);ost=t;if(tryb=='przejscie'&&!document.hidden)petlaPrz(d);
  if(tryb=='gra'&&!document.hidden&&$('op').hidden&&$('ko').hidden){let r=d;while(r>0&&tryb=='gra'){krok(min(r,1/60));r-=1/60}hud();rysuj();if(stan.auto&&!stan.auto.po&&stan.pl.x>=ROG&&stan.pl.on&&stan.pl.a=='bieg')przejscie()}requestAnimationFrame(t=>petla(t))}
wczytaj().then(()=>{$('lad').hidden=true;$('st').hidden=false;$('s1').focus({preventScroll:true});stan=nowy();fit();requestAnimationFrame(petla)}).catch(k=>{$('tx').querySelector('p').textContent='Nie udało się wczytać obrazów. Odśwież stronę.'});
/* bez pliku filmu zostaje sama gra */
const bezFilmu=()=>{$('s1').hidden=$('fi').hidden=true;$('s2').textContent='Zagraj';$('s2').className='gl'};$('vi').onerror=()=>{bezFilmu();if(tryb=='film')poFilmie()};if($('vi').error||$('vi').networkState==3)bezFilmu();

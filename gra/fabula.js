/* Fabuła w ruchu: burza nad miastem, łapanie pioruna, wybór wieżowca, karty rozdziałów, napisy lektora. Dane są w rozdzialy.js. */
/* ---------- burza ---------- */
const BU={cz:3,t:9,b:0,k:0,z:1};   // cz: do następnego uderzenia, t: od ostatniego, b: jasność błysku, k: który wieżowiec, z: ziarno kształtu
function burza(dt){BU.t+=dt;BU.b=max(0,BU.b-dt*(BU.b>.5?5:1.6));if(BU.t>.16&&BU.t-dt<=.16)BU.b=max(BU.b,.75);BU.cz-=dt;if(BU.cz<0&&!stan.grom){BU.cz=rr(6,15)*(ODM=='u'?.55:1);uderz(floor(random()*3))}}
function uderz(k){BU.t=0;BU.b=1;BU.k=k;BU.z=floor(random()*999)+1;const d=rr(.25,1.4);if(ac)setTimeout(()=>DZ.grzmot(PO.pociag?.25:PO.dach?1:.6),d*1000)}
const los=n=>{const v=sin(n*127.1+BU.z*311.7)*43758.5453;return v-floor(v)};
/* łamana pioruna z odnogami; w pikselach gry */
function piorun(x0,y0,x1,y1,gr,al=1,zi=0){const n=13,P=[];for(let i=0;i<=n;i++){const u=i/n,w=i&&i<n?(los(i+zi)-.5)*abs(y1-y0)*.17*(1-u*.5):0;P.push([lerp(x0,x1,u)+w,lerp(y0,y1,u)+(i&&i<n?(los(i+zi+40)-.5)*30:0)])}g.lineJoin='round';g.lineCap='round';
  const G=[P];for(let k=0;k<(zi<300?5:0);k++){const a=P[2+floor(los(k+zi+70)*(n-5))],s=los(k+zi+80)<.5?-1:1,Q=[a];let x=a[0],y=a[1];for(let i=0;i<4;i++){x+=s*(20+60*los(k*9+i+zi+90));y+=20+70*los(k*9+i+zi+130);Q.push([x,y])}G.push(Q)}
  for(const[c,w]of[[CY,3.4],[CJ,1.9],['#fff',1]])G.forEach((L,i)=>{g.globalAlpha=al*(c==CY?.45:1);g.strokeStyle=c;g.lineWidth=gr*w*(i?.34:1);g.beginPath();L.forEach(([x,y],j)=>g[j?'lineTo':'moveTo'](x,y));g.stroke()});g.globalAlpha=1;g.lineCap='butt'}
/* trzy wieżowce daleko za miastem; wysokości w pikselach od linii ulicy */
const DAL=[['wo',.2,540],['ws',.5,600],['wz',.8,556]];
function wiezeWDali(){const s=stan;if(PO.pociag||s.kino>=1)return;const T=wieza();DAL.forEach(([k,u,h],i)=>{if(PO.dach&&NAJ[i]==T)return;const im=IM[k];if(!im?.width)return;const d=PO.dach,w=h*(d?1.25:1)*im.width/im.height,x=W*u+(32-s.kx)*M*(d?.06:.035),y=H-STOPA+(d?170:-150)+s.ky*.1;if(d)h*=1.25;g.globalAlpha=1-(s.kino||0);g.drawImage(im,x-w/2,y-h,w,h);g.globalAlpha=1;
  if(BU.k==i&&BU.t<.34&&!s.grom)piorun(x+(los(3)-.5)*260,-30,x,y-h+4,BU.t<.1?3.4:2,BU.t<.1||BU.t>.16?1:.25)})}
function blyskNieba(){const a=BU.b*(PO.pociag?.1:.3)*(RM?.25:1);if(a>.01){g.fillStyle=`rgba(255,255,255,${a})`;g.fillRect(0,0,W,H)}
  if(ODM=='m'){const q=g.createLinearGradient(0,H*.1,0,H);q.addColorStop(0,'rgba(196,196,196,.12)');q.addColorStop(.6,'rgba(214,214,214,.42)');q.addColorStop(1,'rgba(226,226,226,.5)');g.fillStyle=q;g.fillRect(0,0,W,H)}
  if(ODM=='a'){const m=sin(CZP*31)*sin(CZP*5.3)>.86?.2:.44;g.fillStyle=`rgba(0,0,0,${max(0,m-BU.b*.4)})`;g.fillRect(0,0,W,H)}}
/* mgła przesuwa się też przed postaciami */
function mgla(){if(ODM!='m')return;for(let i=0;i<5;i++){const w=760,x=((i*430+CZP*(16+i*7)-stan.kx*M*(.5+.12*i))%(W+2*w)+W+2*w)%(W+2*w)-w,y=H-150+i*22,q=g.createRadialGradient(x,y,10,x,y,w*.5);q.addColorStop(0,'rgba(235,235,235,.2)');q.addColorStop(1,'rgba(235,235,235,0)');g.save();g.translate(0,y);g.scale(1,.34);g.translate(0,-y);g.fillStyle=q;g.fillRect(x-w,y-w,2*w,2*w);g.restore()}}
/* ---------- łapanie pioruna na dachu ---------- */
/* 0 staje pod iglicą, 1 podnosi rękę z ostrzem, 2 uderza piorun i rośnie moc, 4 wynik, 5,6 skok */
const mocG=()=>MOCE[clamp(floor((ETAPY[ETAP].r-1)/3),0,2)];
function krokGrom(dt){const s=stan,q=s.grom,t0=q.t;q.t+=dt;const po=t=>t0<t&&q.t>=t;s.zt=1.3;s.st=max(s.st,0);
  if(po(1.1)){s.cel='';sz(300,2600,1,.25,.7)}if(po(1.9)){DZ.laduje()}
  if(po(2.1)){BU.z=7;BU.b=1;DZ.huk();DZ.grzmot(1.3);wstrzas(22);s.bl.push({x:s.pl.x,z:s.pl.z+2.2,r:520,c:CY,t:0,a:0,k:1});ton(70,38,1.6,.6)}
  if(q.t>2.1&&q.t<3.9){wstrzas(3.5);if(random()<dt*26){BU.z=floor(random()*999)+1;BU.b=max(BU.b,.5);odlam(s.pl.x+rr(-.5,.5),s.pl.z+rr(.2,2.4),3,CJ,5);sz(1500,5000,.08,.22)}q.moc=mocG()*smo((q.t-2.1)/1.8)}
  if(po(3.9)){q.moc=mocG();glos(mocG()<100?'slaby':'pelny');napis(s.pl.x,s.pl.z+3,mocG()<100?'Za słaby piorun':'Pełna moc!',mocG()<100?RE:CJ)}
  if(po(6.9))sz(200,4200,.9,.5,.6);if(po(7.6)&&!q.kon){q.kon=1;if(mocG()<100)ciecie();else final()}}
function bohaterGrom(dt){const s=stan,p=s.pl,q=s.grom;p.vx=0;p.blk=0;p.uni=0;p.inv=1;p.buf=null;p.patrz=0;p.przodem=0;p.cbt=0;s.cios=0;p.f=1;p.x+=clamp(MASZT-p.x,-dt*1.2,dt*1.2);p.z=pod(p.x,p.z+.1);p.on=1;
  if(q.t<1.1){if(p.a!='stoi')gra(p,'stoi');p.lufy=null;p.t+=dt;p.c.ost*=.02**dt}else{if(p.a!='promien'){p.wer='strzal';p.dwa=0;p.tr=0;gra(p,'promien')}p.t=min(p.t+dt,.13);const d=q.t>2.1&&q.t<3.9?rr(-.03,.03):0;p.lufy=[{wsp:1},{d:[.14+d,.99]}];p.c.ost+=(1-p.c.ost)*(1-.002**dt);p.c.sk=1.25}ozyw(p,dt)}
function rysujGrom(){const s=stan,q=s.grom;if(!q)return;const p=s.pl,T=p.c.tip[1],x=X(T[0]),y=Z(T[1]);
  if(q.t>1.2&&q.t<2.1){const u=(q.t-1.2)/.9;for(let i=0;i<6;i++){const a=i+q.t*7,r=(1-u)*170+16;g.fillStyle=i%2?CY:CJ;g.beginPath();g.arc(x+cos(a)*r,y+sin(a)*r*.6,3+2*u,0,7);g.fill()}}
  if(q.t>2.1&&q.t<3.9){const m=mocG()/100;piorun(x+(los(1)-.5)*340,-60,x,y,5+9*m,1);if(m>.5)piorun(x+(los(2)-.5)*620,-60,x,y,2+5*m,.9,17);if(m>.9)piorun(x+(los(4)-.5)*900,-60,x,y,9,.95,31);
    for(let i=0;i<4+8*m;i++){const a=los(i+200)*6.28,r=60+130*los(i+230);piorun(x,y,X(p.x)+cos(a)*r*.7,Z(p.z+.9)+sin(a)*r,1.5,.8,i*13+300)}}
  if(q.t>6.7){const u=clamp((q.t-6.7)/.85,0,1),h=(1-u)*W*.3;g.fillStyle=CY;g.fillRect(X(p.x)-3,0,6,H);g.fillRect(X(p.x)-h,Z(p.z+1)-2,2*h,4)}}
/* pasek mocy i biel skoku: poza zbliżeniem kamery */
function rysujMoc(){const s=stan,q=s.grom;if(!q)return;
  if(q.moc!=null){const w=min(420,W*.6),a=W/2-w/2,b=H*.2,k=q.moc/100;g.fillStyle='#000';g.fillRect(a-8,b-8,w+16,34);g.fillStyle=k<.99&&q.t>3.9?RE:CY;g.fillRect(a,b,w*k,18);g.fillStyle='#fff';g.fillRect(a+w-3,b-8,3,34);g.font='800 46px "Big Shoulders Display","Arial Narrow",sans-serif';g.textAlign='center';g.lineWidth=8;g.lineJoin='round';g.strokeStyle='#000';const t='Moc pioruna '+floor(q.moc)+'%';g.strokeText(t,W/2,b-22);g.fillText(t,W/2,b-22)}
  if(q.t>6.7){const u=clamp((q.t-6.7)/.85,0,1);g.globalAlpha=u*u;g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}
/* ---------- głosy ---------- */
const GL={};function glos(k){if(cisza)return;const a=GL[k]??=new Audio('glos-'+k+'.mp3');a.currentTime=0;a.volume=.9;a.play().catch(()=>{})}
/* ---------- karty rozdziałów ---------- */
const nazwaR=r=>'Rozdział '+(r+1),tytul=r=>ROZDZIALY[r].n||nazwaR(r);
let nzT=0,nzT2=0;
/* napis u dołu, bez zatrzymywania gry: nowy rozdział albo nowe miejsce */
function tabliczka(duza){const E=ETAPY[ETAP],n=$('nz');n.textContent='';const m=el('small','',nazwaR(E.r)+(duza&&ROZDZIALY[E.r].n?'':', starcie '+(E.j+1)));n.append(m,duza&&ROZDZIALY[E.r].n?ROZDZIALY[E.r].n:PO.dach?WIEZE[wieza()].n:PO.n||'Ulica');clearTimeout(nzT);clearTimeout(nzT2);nzT=setTimeout(()=>n.classList.add('on'),150);nzT2=setTimeout(()=>n.classList.remove('on'),duza?4200:2700)}
const opisKarty=(r,po)=>{const T=WIEZE[kolej()[floor((r-1)/3)]];return ROZDZIALY[r].opis||(r==0?'':po?'Piorun był za słaby. Skok przeniósł cię tylko w okolice kolejnego wieżowca. Następny cel: '+T.n+'.':(r%3==1?'Cel: ':r%3==0?'Ostatnia prosta. Cel: ':'Coraz bliżej. Cel: ')+T.n+'.')};
/* cięcie: miasto gaśnie, karta rozdziału albo wjazd na dach, potem nowe starcie */
let KA=null;
function ciecie(){const a=ETAPY[ETAP],b=ETAPY[ETAP+1],z=!!stan.grom;tryb='karta';document.body.classList.add('kino');$('op').hidden=$('ko').hidden=true;const k=$('kr');k.hidden=false;k.className=z?'bialo':'';$('krt').textContent=$('kro').textContent=$('krn').textContent='';void k.offsetWidth;k.classList.add('on');
  setTimeout(()=>{if(tryb!='karta')return;if(a.r==0&&b.r==1&&!WIE){wyborWiezy();return}if(b.m==6)wjazd();else karta(b.r,z)},z?500:480)}
function karta(r,z){const k=$('kr');k.className='on';$('krn').textContent=ROZDZIALY[r].n?nazwaR(r):'';$('krt').textContent=tytul(r);$('kro').textContent=opisKarty(r,z);k.classList.add('txt');KA={t:0,z}}
function pokazEtap(){const z=KA?.z;KA=null;druga(0);tryb='gra';const k=$('kr');k.classList.remove('on','txt');setTimeout(()=>k.hidden=tryb!='karta'||!KA,460);if(z){const p=stan.pl;p.on=0;p.z=3.2;p.skoki=1;gra(p,'spada');stan.bl.push({x:p.x,z:4,r:420,c:CY,t:0,a:0,k:1},{x:p.x,z:4,r:260,c:'#fff',t:0,a:0,k:1});odlam(p.x,3.6,40,CJ,8);DZ.huk();wstrzas(12)}
  koniecPrz();ujecie()}
/* wjazd na dach: krótki film z windy danego wieżowca */
function wjazd(){const v=$('vw'),k=$('kr');k.className='on';v.hidden=false;v.muted=cisza;v.volume=.7;const dalej=()=>{if(!v.onended)return;v.onended=v.onerror=null;v.pause();v.hidden=true;k.className='on';KA={t:0};pokazEtap()};v.onended=v.onerror=dalej;KA=null;k.onclick=dalej;v.src='winda-'+wieza(ETAP+1).toLowerCase()+'.mp4';v.play().catch(()=>{v.muted=true;v.play().catch(dalej)});wjazd.pomin=dalej}
addEventListener('keydown',e=>{if(tryb!='karta'||e.repeat||!['Escape',' ','Enter'].includes(e.key)||!$('ww').hidden)return;e.preventDefault();if(!$('vw').hidden)wjazd.pomin?.();else if(KA&&KA.t>.6)KA.t=9});
$('kr').addEventListener('click',()=>{if(KA&&KA.t>.6)KA.t=9});
function petlaKarty(d){if(KA){KA.t+=d;if(KA.t>3.6)pokazEtap()}}
/* ---------- wybór wieżowca ---------- */
const ZN={ORG:'<path d="M4 32h40M12 30 15 14h18l3 16"/><path class="c" d="M13 26h22"/>',SP:'<path d="M22 6v36C12 36 8 28 8 20V10zM26 6v36c10-6 14-14 14-22V10z"/><path class="c" d="M12 16h6M30 16h6"/>',ZAR:'<circle cx="24" cy="24" r="8"/><circle class="c" cx="24" cy="24" r="2"/><path d="M24 4v8M24 36v8M4 24h8M36 24h8M10 10l5 5M33 33l5 5M38 10l-5 5M15 33l-5 5"/>'};
function wyborWiezy(){if(demo){ustawWieze(NAJ[floor(random()*3)]);return}glos('wybor');const L=$('wwl');L.innerHTML=NAJ.map((k,i)=>`<button data-w="${k}"><svg viewBox="0 0 48 48" aria-hidden="true">${ZN[k]}</svg><b>${WIEZE[k].n}</b><span>${WIEZE[k].kto}. Na dachu czeka ${WIEZE[k].szef}.</span>${DOTYK?'':`<small>Klawisz ${i+1}</small>`}</button>`).join('');for(const b of L.children)b.onclick=()=>ustawWieze(b.dataset.w);$('ww').hidden=false;$('ww').tabIndex=-1;$('ww').focus()}
function ustawWieze(k){const i=NAJ.indexOf(k);WIE=[0,1,2].map(q=>NAJ[(i+q)%3]);$('ww').hidden=true;karta(1)}
addEventListener('keydown',e=>{if($('ww').hidden||e.repeat)return;const B=[...$('wwl').children],i=B.indexOf(document.activeElement),k=e.key.toLowerCase();if('123'.includes(k)&&B[+k-1]){e.preventDefault();B[+k-1].click()}else if(k=='arrowright'||k=='arrowdown'||k=='d'){e.preventDefault();B[(i+1)%3].focus()}else if(k=='arrowleft'||k=='arrowup'||k=='a'){e.preventDefault();B[(i<1?3:i)-1].focus()}});
/* ---------- lista rozdziałów ---------- */
let wybR=0;
function oknoRozdzialow(o=1){$('rd').hidden=!o;if(!o){document.activeElement?.blur?.();return}$('op').hidden=$('ko').hidden=$('zp').hidden=$('kt').hidden=true;for(const q in K)K[q]=0;if(tryb=='gra')wybR=ETAPY[ETAP].r;listaR()}
function listaR(){const N=konto?.rek.poziom??0,L=$('rdl'),S=$('rds');L.textContent=S.textContent='';ROZDZIALY.forEach((r,i)=>{const b=el('button',i==wybR?'gl':'');b.append(el('small','',nazwaR(i)),el('b','',r.n||'Nazwa wkrótce'));const k=el('i');for(let j=0;j<5;j++)k.append(el('u',i*5+j<N?'ok':i*5+j==N?'tu':''));b.append(k);b.setAttribute('aria-pressed',i==wybR);b.onclick=()=>{wybR=i;listaR();S.children[0]?.focus()};L.append(b)});
  ROZDZIALY[wybR].s.forEach(([m],j)=>{const b=el('button','',`${j+1}. ${m==6?'Dach':POZ[m].n||'Ulica'}`);b.onclick=()=>odEtapu(wybR*5+j);S.append(b)});$('rdh').textContent='Starcia: '+tytul(wybR)}
/* start od wybranego starcia; wspomnienia zostają */
function odEtapu(i,x,f=0){const pk=stan?.pk||[],w=WIE;if(tryb=='wstep')stan=nowy();stan.pkt={x:x??((i&&filmDalej(i-1)?.x)||ETAPY[i].m&&POZ[ETAPY[i].m].wej?.lewo+1.6||2.5)+1.5,f,pk:[...pk],po:i,wie:w||(i>4?NAJ:null)};audio();graj(1)}
/* ---------- zakończenie ---------- */
function final(){const s=stan;tryb='gra';rekordy(1);const t=s.czas;panel('Skok się udał','Trzeci piorun był dość silny. NOCK wraca do swojej rzeczywistości, a droga za nim się zamyka. Pokonani: '+s.pok+'. Czas: '+floor(t/60)+' min '+floor(t%60)+' s.','Zagraj jeszcze raz',1)}
/* krótki oddech między falami: wspomnienie wybiera się raz, na końcu starcia */
function oddech(){const s=stan,p=s.pl;p.hp=min(100,p.hp+15);p.en=100;napis(p.x,p.z+2.45,'Wracają siły',CJ);autozapis()}
/* ---------- film i napisy lektora ---------- */
function petlaFilmu(){const v=$('vi'),t=v.currentTime,q=NAPISY.find(n=>t>=n[0]&&t<n[1]),e=$('nap'),x=q?q[2]:'';if(e.textContent!=x)e.textContent=x;if(v.duration&&v.duration-t<.42&&t>5)poFilmie(1)}

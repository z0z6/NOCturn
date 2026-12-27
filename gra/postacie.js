/* Postacie na żywo: modele z Blendera, ruch z nagrań prawdziwych ludzi (baza CMU), przenikanie póz, fizyka płaszcza, twarde światło */
const Q={mul(o,a,b){const w=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],x=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],y=a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],z=a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0];o[0]=w;o[1]=x;o[2]=y;o[3]=z;return o},
  norm(o){const l=1/(Math.hypot(o[0],o[1],o[2],o[3])||1);for(let i=0;i<4;i++)o[i]*=l;return o},os(x,y,z,a){const s=Math.sin(a/2);return[Math.cos(a/2),x*s,y*s,z*s]},
  rot(q,v){const[w,x,y,z]=q,a=2*(y*v[2]-z*v[1]),b=2*(z*v[0]-x*v[2]),c=2*(x*v[1]-y*v[0]);return[v[0]+w*a+y*c-z*b,v[1]+w*b+z*a-x*c,v[2]+w*c+x*b-y*a]},
  norm3(v){const l=Math.hypot(v[0],v[1],v[2])||1;return[v[0]/l,v[1]/l,v[2]/l]},
  zosi(x,y,z){const t=x[0]+y[1]+z[2];let q;if(t>0){const s=Math.sqrt(t+1)*2;q=[s/4,(y[2]-z[1])/s,(z[0]-x[2])/s,(x[1]-y[0])/s]}else if(x[0]>y[1]&&x[0]>z[2]){const s=Math.sqrt(1+x[0]-y[1]-z[2])*2;q=[(y[2]-z[1])/s,s/4,(y[0]+x[1])/s,(z[0]+x[2])/s]}else if(y[1]>z[2]){const s=Math.sqrt(1+y[1]-x[0]-z[2])*2;q=[(z[0]-x[2])/s,(y[0]+x[1])/s,s/4,(z[1]+y[2])/s]}else{const s=Math.sqrt(1+z[2]-x[0]-y[1])*2;q=[(x[1]-y[0])/s,(z[0]+x[2])/s,(z[1]+y[2])/s,s/4]}return Q.norm(q)},
  miedzy(a,b){const d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2],q=[1+d,a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];if(d<-.999)return[0,0,1,0];return Q.norm(q)}};
let RU,RB,MO,MB,NB=21,NP,WIATR=0;   // WIATR: m/s, ustawia go pogoda w grze
const SKALA={boh:1,org:1,por:1.04,szef:1.42,str:1,dyr:1,tar:1.04,gon:1,cien:1,lac:1,cen:1,zar:1,cyb:1.04,trn:1.16,szp:1.1,plu:1},BAZA={str:'org',dyr:'org',gon:'org',tar:'por',cien:'org',lac:'org',cen:'org',cyb:'por',trn:'por',szp:'tan',plu:'tan'},PLASZCZ={boh:{r:[.182,.146],t:.03,l:[.28,.27],w:[.055,.055],k:1,s:[20,7,5.2,5.2],n:1.12,g:1.16},org:{r:[.174,.138],t:.03,l:[.3,.33],w:[.058,.06],k:1,s:[23,8,4.9,5.8],n:1.12,g:1.14}},
  NOGI=[[[13,14,.112,.075],[14,15,.075,.06]],[[17,18,.112,.075],[18,19,.075,.06]]];
/* która część nagrania pasuje do stanu gry */
PLASZCZ.str=PLASZCZ.dyr=PLASZCZ.lac=PLASZCZ.cen=PLASZCZ.org;PLASZCZ.cien={...PLASZCZ.org,l:[.42,.46],w:[.06,.07]};PLASZCZ.zar={r:[.176,.15],t:.03,l:[.42,.5],w:[.05,.075],k:1,s:[17,6,4.6,4.2],n:1.14,g:1.12};
const KLIP=(o,k)=>{const a=o.a;k=BAZA[k]||k;if(k=='boh')return a=='stoi'?'poza':a=='garda'?'poza2':a=='traf'?'garda':a=='slizg'?'unik':a=='promien'?o.wer||'strzal':a=='zniew'?'g_zar':a;
  if(k=='tan'||k=='zar'){if(a=='cios')return o.kc||(k=='tan'?'t1':'czar');const p={traf:'tr_',odskok:'od_'}[a];if(p)return p+k;if(k=='tan')return{stoi:'g_tan',garda:'g_tan',idzie:'i_tan',bieg:'bieg_t',salto:'susm'}[a]||a;return/stoi|garda|idzie|bieg|celuje/.test(a)?'g_zar':a}
  if(a=='stoi')return k=='org'?'stoi':'stoi2';if(a=='cios')return o.kc||(k=='szef'?'mlot':k=='por'?'p1':'o1');const p={garda:'g_',idzie:'i_',traf:'tr_',odskok:'od_'}[a];return p?p+k:a=='blok'?'bl_por':a=='celuje'||a=='znika'?'g_'+k:a=='czar'?'czarn':a};
const dl=n=>RU.r[n].n/60;
class Cialo{
  constructor(k){this.k=k;this.s=SKALA[k];this.q=Array.from({length:NB},()=>[1,0,0,0]);this.off=Array.from({length:NB},()=>[1,0,0,0]);this.oz=0;this.z=.98;this.wag=0;this.nr=-1;this.yaw=null;this.J=Array.from({length:NB},()=>[0,0,0]);this.M=new Float32Array((NB+2*NP)*12);this.fl=0;this.fv=0;this.fs=0;this.fw=0;this.ost=0;this.sk=1;this.pas=null;this.tip=[[0,0,0,0],[0,0,0,0]];this.gie=new Float32Array(4);this.kon=[null,null];this.pr=0;this.py=0}
  uderz(v,b=0){this.fv+=v;this.fw+=b}
  krok(o,dt){
    const n=KLIP(o,this.k),R=RU.r[n],t=Math.max(0,o.t)*60,N=R.n;let i=Math.floor(t),u=t-i,j;if(R.p){i=((i%N)+N)%N;j=(i+1)%N}else{i=Math.min(i,N-1);j=Math.min(i+1,N-1)}
    const B=RB,a0=R.o/2+i*84,b0=R.o/2+j*84,Z=R.o/2+N*84,q=this.q,ny=[];
    for(let b=0;b<NB;b++){const a=a0+b*4,c=b0+b*4;let d=0;for(let k=0;k<4;k++)d+=B[a+k]*B[c+k];const s=d<0?-1:1,r=[0,0,0,0];for(let k=0;k<4;k++)r[k]=B[a+k]*(1-u)+s*B[c+k]*u;ny.push(Q.norm(r))}
    const nz=(B[Z+i*2]*(1-u)+B[Z+j*2]*u)/8000;
    if(this.nr!=o.nr){const pierw=this.nr<0;this.nr=o.nr;if(!pierw){for(let b=0;b<NB;b++){const p=q[b],v=ny[b],e=Q.mul([0,0,0,0],p,[v[0],-v[1],-v[2],-v[3]]);if(e[0]<0)for(let k=0;k<4;k++)e[k]*=-1;this.off[b]=e}this.oz=this.z-nz;this.wt=0;this.wag=1;this.tau={c1:.04,c2:.042,c3:.04,c4:.055,seria:.032,wyrzut:.045,wznos:.05,doskok:.038,cios:.08,blok:.032,traf:.045,salto:.07,unik:.045,szus:.035,wgore:.04,skok2:.05,pada:.055,lot:.05,mlyn:.06,pow:.05,pow3:.05,zrzut:.04,laduj:.022,wir:.05,kop:.05,sruba:.05,riposta:.03,zwrot:.05,hamuje:.06,g_org:.1,g_por:.1,g_szef:.14,i_org:.09,i_por:.1,i_szef:.13,stoi:.17,stoi2:.17,o1:.07,o2:.07,o3:.06,o4:.07,p1:.08,p2:.08,p3:.08,mlot:.1,mlot2:.11,bl_por:.035,tr_org:.035,tr_por:.04,tr_szef:.06,od_org:.045,od_por:.05,poza:.13,poza2:.11,uklon:.12,kroczy:.1,strzal:.055,strzal2:.075,strzalp:.05,strzalp2:.07,g_tan:.11,i_tan:.1,bieg_t:.09,t1:.08,t2:.09,t3:.07,susm:.05,pluj:.09,szarza:.08,g_zar:.16,czar:.12,czarn:.12}[n]||.066}}
    this.wt=(this.wt||0)+dt;const wx=this.wt/(this.tau||.066);if(this.nr>=0)this.wag=wx<9?(1+wx)*Math.exp(-wx):0;const w=this.wag;
    // wstrząs po trafieniu: sprężyna w kręgosłupie
    for(const[p,v]of[['fl','fv'],['fs','fw']]){this[v]+=(-190*this[p]-15*this[v])*dt;this[p]+=this[v]*dt}
    const f1=clamp(this.fl,-.9,.9),f2=clamp(this.fs,-.7,.7),G=k=>Q.mul([0,0,0,0],Q.os(0,1,0,-f1*k),Q.os(0,0,1,f2*k)),g1=G(.35),g2=G(.75),g3=G(1.05);
    for(let b=0;b<NB;b++){let r=ny[b];if(w>.003){const e=this.off[b],x=Q.norm([1-w+e[0]*w,e[1]*w,e[2]*w,e[3]*w]);r=Q.mul([0,0,0,0],x,r)}if(b>0&&b<13&&(Math.abs(f1)+Math.abs(f2)>.002))r=Q.mul([0,0,0,0],b==1?g1:b==3||b==4?g3:g2,r);q[b]=r}
    // wzrok podąża za wrogiem także w górę i w dół
    this.gl=(this.gl||0)+((o.patrz||0)-(this.gl||0))*(1-Math.exp(-dt*9));if(Math.abs(this.gl)>.004){q[3]=Q.mul([0,0,0,0],Q.os(0,1,0,-this.gl*.45),q[3]);q[4]=Q.mul([0,0,0,0],Q.os(0,1,0,-this.gl),q[4])}
    this.z=nz+this.oz*w;
    // obrót ciała: pełny obrót w stronę kamery zamiast przeskoku
    const cel=o.kier??(o.przodem?-Math.PI/2:o.f>0?-.24:-Math.PI+.24);if(this.yaw==null||o.kier!=null)this.yaw=cel;const d=cel-this.yaw,mx=dt*17;this.yaw+=Math.abs(d)<mx*.25?d:clamp(d*(1-Math.exp(-dt*16)),-mx,mx);
    this.uklad(o,dt)}
  uklad(o,dt){const s=this.s,q=this.q,J=this.J,Y=o.prz||o.poch?Q.mul([0,0,0,0],Q.os(0,0,1,this.yaw),Q.mul([0,0,0,0],Q.os(1,0,0,o.prz||0),Q.os(0,1,0,o.poch||0))):Q.os(0,0,1,this.yaw),W=this.wq??=Array.from({length:NB},()=>[1,0,0,0]),M=this.M,T=(RU.jb??=RU.jt.map((v,i)=>i==4?[v[0],v[1],v[2]-.05]:v)),y=o.y||0;
    const kol=o.nog||0;for(let b=0;b<NB;b++)Q.mul(W[b],Y,q[b]);
    J[0]=[o.x,y,o.z+this.z*s];for(let b=1;b<NB;b++){const p=RU.pa[b],a=T[b],c=T[p],v=Q.rot(W[p],[(a[0]-c[0])*s,(a[1]-c[1])*s,(a[2]-c[2])*s]),P=J[p];J[b]=[P[0]+v[0],P[1]+v[1],P[2]+v[2]]}
    // tarcza stoi pionowo przed ciałem, a pistolet patrzy tam, gdzie strzelec; reszta ciała idzie z nagrania
    if(this.k=='tar')this.ramie('tw',!(o.otw>0||/traf|lot|pada|wstaje/.test(o.a)),[6,7,8],1,dt,(P,w)=>{const c=o.f>0?-1:1,X=Q.rot(Y,[1,0,0]),gl=(J[4][0]-J[0][0])*X[0]+(J[4][1]-J[0][1])*X[1],e=Q.rot(Y,[Math.max(.36,gl+.2),.02*c,0]);return{E:[J[0][0]+e[0],J[0][1]+e[1],o.z+(this.z*.6+.52)*s],a:Q.norm3([.1*o.f,0,1]),n:Q.rot(Y,[.72,.69*c,.05])}});
    if(this.k=='boh')this.strzelec(o,dt,y);
    if(this.k=='zar'||this.k=='szp')this.gest(o,dt,Y);
    if(this.k=='str'||this.k=='cyb')this.ramie('tw',!!o.mierz,[10,11,12],-1,dt,(P,w)=>{const m=this.mz=o.mierz||this.mz,d=Q.norm3([m[0]-P[0],-(P[1]-y)*.6,m[1]-P[2]]);return{E:P.map((v,i)=>v+d[i]*.29*s),a:d,n:[-d[2]*d[0]/(Math.hypot(d[0],d[1])||1),0,Math.hypot(d[0],d[1])]}});
    for(let b=0;b<NB;b++)this.mac(b,W[b],J[b],[T[b][0]*s,T[b][1]*s,T[b][2]*s]);
    // ostrza: stała krzywizna szabli i ugięcie, które rośnie z szybkością zamachu; koniec ostrza zostaje w tyle za ruchem
    if(this.k=='boh')for(const[i,b,z]of[[0,7,1],[1,11,-1]]){const c=T[b],D=.68*this.ost*this.sk,G=this.gie,q=i*2,R=Q.rot(W[b],[0,.95*z,.07]),P=[J[b][0]+R[0]-J[0][0],J[b][1]+R[1]-J[0][1],J[b][2]+R[2]-J[0][2]],A=this.kon[i];
      if(A&&dt>0){const v=P.map((p,k)=>clamp((p-A[k])/dt,-34,34)),X=Q.rot(W[b],[1,0,0]),N=Q.rot(W[b],[0,0,1]),vx=v[0]*X[0]+v[1]*X[1]+v[2]*X[2],vz=v[0]*N[0]+v[1]*N[1]+v[2]*N[2],u=1-Math.exp(-dt*(Math.abs(vx)+Math.abs(vz)>8?34:13));
        G[q]+=(-.105-.0062*Math.max(0,vx)-.003*Math.max(0,-vx)-G[q])*u;G[q+1]+=(-.0052*vz-G[q+1])*u}else if(!A)G[q]=-.105;this.kon[i]=P;
      const F=u=>{const e=u*u*Math.min(1.5,this.ost*this.sk),v=Q.rot(W[b],[G[q]*e,(.27+D*u)*z,.07+G[q+1]*e]);return[J[b][0]+v[0],(J[b][2]+v[2])*.99255+(J[b][1]+v[1])*.12187]},a=F(1),d=F(.42);this.tip[i]=[a[0],a[1],d[0],d[1]]}
    const C=PLASZCZ[this.k];if(C)this.plaszcz(C,o,dt,Y,W,J)}
  /* strzał: ramię prosto na cel (kierunek w płaszczyźnie obrazu), druga ręka podpiera nadgarstek albo strzela w przeciwną stronę
     o.lufy: [lewa, prawa], każda to {d:[dx,dz]} albo {x,z} celu; wiązka w grze zaczyna się w wylot() i biegnie wzdłuż tego samego przedramienia */
  strzelec(o,dt,y){const L=o.lufy||[],K=this.kk??=[[1,0],[1,0]],s=this.s;
    for(const[i,r,p,h,sg,n]of[[0,6,7,8,1,'sl'],[1,10,11,12,-1,'sp']]){const c=L[i];this.ramie(n,!!c&&!c.wsp,[r,p,h],sg,dt*1.9,P=>{if(c&&!c.wsp){if(c.d)K[i]=c.d;else{const a=c.x-P[0],b=c.z-(P[2]*.99255+P[1]*.12187),l=Math.hypot(a,b)||1;K[i]=[a/l,b/l]}}const d=[K[i][0],0,K[i][1]];return{E:P.map((v,j)=>v+d[j]*.29*s),a:d,n:[-d[2]*Math.sign(d[0]||1),0,Math.abs(d[0])+.001]}})}
    for(const[i,r,p,h,sg,n,q]of[[0,6,7,8,1,'wl',11],[1,10,11,12,-1,'wp',7]]){const c=L[i],J=this.J;this.ramie(n,!!c?.wsp,[r,p,h],sg,dt*1.7,P=>{const C=J[q],H=J[q+1],T=[0,1,2].map(j=>lerp(C[j],H[j],.72)+(j==2?-.075:0));return this.siegnij(P,T,[0,i?-.5:.5,-1])})}}
  /* punkt wylotu i kierunek wiązki na ekranie: dokładnie oś przedramienia */
  wylot(i){const J=this.J,A=J[i?11:7],B=J[i?12:8],a=[A[0],A[2]*.99255+A[1]*.12187],b=[B[0],B[2]*.99255+B[1]*.12187],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,d=[(b[0]-a[0])/l,(b[1]-a[1])/l];return{x:b[0]+d[0]*.03,z:b[1]+d[1]*.03,dx:d[0],dz:d[1]}}
  /* dłoń w punkcie T, łokieć w stronę b */
  siegnij(S,T,b){const s=this.s,l1=.29*s,l2=.27*s,D=T.map((v,j)=>v-S[j]),L=clamp(Math.hypot(...D),.12,l1+l2-.004),n=Q.norm3(D),k=b[0]*n[0]+b[1]*n[1]+b[2]*n[2],p=Q.norm3(b.map((v,j)=>v-n[j]*k)),x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(1e-6,l1*l1-x*x)),E=S.map((v,j)=>v+n[j]*x+p[j]*h);return{E,a:Q.norm3(T.map((v,j)=>v-E[j])),n:Q.norm3(p.map(v=>-v))}}
  /* Zarządca trzyma ręce rozłożone, a przy rzucaniu kieruje je na cel; Szpon w skoku wyciąga szpony */
  gest(o,dt,Y){const z=this.k=='zar',cz=z?o.czaruje||o.a=='cios':o.a=='salto'||o.a=='lot'&&o.sus;for(const[r,p,h,sg,n]of[[6,7,8,1,'gl_'],[10,11,12,-1,'gp']])this.ramie(n,z&&!/traf|lot|pada|wstaje/.test(o.a)||cz,[r,p,h],sg,dt*.8,P=>{const m=this.gm=lerp(this.gm??0,cz?1:0,Math.min(1,(dt||0)*7)),f=Q.rot(Y,[1,0,0]),l=Q.rot(Y,[0,sg,0]),t=o.mierz&&cz?Q.norm3([o.mierz[0]-P[0],0,o.mierz[1]-P[2]]):[f[0],f[1],.25],a=[0,1,2].map(j=>f[j]*(sg<0?.62:-.5)+l[j]*.3+(j==2?-.62:0)),d=Q.norm3(a.map((v,j)=>lerp(v,t[j]+l[j]*.16,m)));return{E:P.map((v,j)=>v+d[j]*.29*this.s),a:Q.norm3(d.map((v,j)=>v+(j==2?.3*(1-m):0)+f[j]*.25*(1-m))),n:Q.norm3([-d[2]*f[0],-d[2]*f[1],.4])}})}
  /* ręka ustawiona wprost: łokieć w punkcie E, przedramię wzdłuż a, grzbiet dłoni w stronę n */
  ramie(k,wl,[r,p,h],sg,dt,cel){const u=this[k]=clamp((this[k]||0)+(wl?1:-1)*(dt||0)*7,0,1);if(!u)return;const w=u*u*(3-2*u),J=this.J,W=this.wq,s=this.s,T=RU.jt,C=cel(J[r],w),baza=(a,n)=>{const v=a.map(x=>x*sg),x=Q.norm3([v[1]*n[2]-v[2]*n[1],v[2]*n[0]-v[0]*n[2],v[0]*n[1]-v[1]*n[0]]),z=[x[1]*v[2]-x[2]*v[1],x[2]*v[0]-x[0]*v[2],x[0]*v[1]-x[1]*v[0]];return Q.zosi(x,v,z)},
      mix=(b,q)=>{const a=W[b],d=a[0]*q[0]+a[1]*q[1]+a[2]*q[2]+a[3]*q[3]<0?-1:1;for(let i=0;i<4;i++)a[i]=a[i]*(1-w)+q[i]*d*w;Q.norm(a)},D=Q.norm3([0,1,2].map(i=>C.E[i]-J[r][i]));
    mix(r,baza(D,C.n));const q=baza(C.a,C.n);mix(p,q);mix(h,q);J[p]=J[p].map((v,i)=>v*(1-w)+C.E[i]*w);const f=Q.rot(W[p],[0,1,2].map(i=>(T[h][i]-T[p][i])*s));J[h]=J[p].map((v,i)=>v+f[i])}
  mac(b,q,p,j,d,s){const M=this.M,o=b*12,[w,x,y,z]=q,r=[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y),2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x),2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)];if(s)for(let c=0;c<3;c++){const t=(r[c]*d[0]+r[3+c]*d[1]+r[6+c]*d[2])*(s-1);r[c]+=d[0]*t;r[3+c]+=d[1]*t;r[6+c]+=d[2]*t}for(let k=0;k<3;k++){M[o+k*4]=r[k*3];M[o+k*4+1]=r[k*3+1];M[o+k*4+2]=r[k*3+2];M[o+k*4+3]=p[k]-(r[k*3]*j[0]+r[k*3+1]*j[1]+r[k*3+2]*j[2])}}
  /* pasy płaszcza: dwa ogniwa na pas, ciążenie, opór powietrza, zderzenia z nogami */
  plaszcz(C,o,dt,Y,W,J){   // przy salcie i przewrocie materiał trzyma się obrotu bioder
    const pion=Q.rot(W[0],[0,0,1])[2],prz=clamp((.8-pion)/.5,0,1);if(prz>0){const a=W[0],d=Y[0]*a[0]+Y[1]*a[1]+Y[2]*a[2]+Y[3]*a[3]<0?-1:1;Y=Q.norm([0,1,2,3].map(i=>Y[i]*(1-prz)+a[i]*d*prz))}
const n=NP,h=RU.jt[0][2],S=this.pas,sw=[];const K=[];
    for(let k=0;k<n;k++){const a=k/n*2*Math.PI,c=Math.cos(a),s=Math.sin(a),A=[c*C.r[0],s*C.r[1],h+C.t],B=[c*(C.r[0]+C.w[0]),s*(C.r[1]+C.w[0]),h+C.t-C.l[0]],D=[c*(C.r[0]+C.w[1]+C.w[0]),s*(C.r[1]+C.w[1]+C.w[0]),h+C.t-C.l[0]-C.l[1]];const wa=Q.rot(W[0],[A[0],A[1],A[2]-h]),P=[J[0][0]+wa[0],J[0][1]+wa[1],J[0][2]+wa[2]];const er=Q.rot(W[0],[1,0,0]),ey=Math.atan2(er[1],er[0]);K.push({A,B,D,P,e:[Math.cos(a+ey),Math.sin(a+ey)]})}
    if(!S||Math.abs(S[0].p1[0]-J[0][0])>3){this.pas=K.map(k=>{const f=(X)=>{const v=Q.rot(Y,[X[0],X[1],X[2]-h]);return[J[0][0]+v[0],J[0][1]+v[1],J[0][2]+v[2]]};const a=f(k.B),b=f(k.D);return{p1:a,p2:b,o1:[...a],o2:[...b]}})}
    // w pionie materiał jedzie razem z ciałem, więc przy opadaniu tylko się unosi, a nie podwija do pasa
    {const dz=J[0][2]-(this.jz??J[0][2]);this.jz=J[0][2];if(dz<0&&dz>-.6&&prz<.5)for(const z of this.pas)for(const k of['p1','o1','p2','o2'])z[k][2]+=dz*.82}
    const Z=this.pas,m=dt>0?Math.max(1,Math.ceil(dt/.0085)):0,h1=m?dt/m:0,pk=o.z>o.gr+.08?clamp((.7-Math.min(Math.abs(J[13][2]-J[15][2]),Math.abs(J[17][2]-J[19][2]))/this.s)/.25,0,1):0,kap=[[13,14,.118,.085],[14,15,.09,.075],[17,18,.118,.085],[18,19,.09,.075]];
    this.cw=(this.cw||0)+(dt||0);for(let it=0;it<m;it++){for(let k=0;k<n;k++){const e=K[k],z=Z[k],wi=WIATR*(.2+.11*Math.sin(this.cw*10+k*1.4));for(const[p,oo,c0,sp,mx]of[[z.p1,z.o1,e.P,C.s[0],C.l[0]],[z.p2,z.o2,z.p1,C.s[1],C.l[1]*(1-.42*pk)]]){const r=c0===e.P?[e.B[0]-e.A[0],e.B[1]-e.A[1],e.B[2]-e.A[2]]:[e.D[0]-e.B[0],e.D[1]-e.B[1],e.D[2]-e.B[2]],v=Q.rot(Y,r),dr=Math.exp(-h1*C.s[2]);
          for(let i=0;i<3;i++){const vel=(p[i]-oo[i])*dr,ac=(c0[i]+v[i]-p[i])*sp*(1+prz*4)+(i==2?-C.s[3]*(1-prz)+Math.abs(wi)*.25:i==0?wi*(c0===e.P?2.2:1.35):0);oo[i]=p[i];p[i]+=vel+ac*h1*h1}
          if(prz<.3){const mz=c0[2]-(c0===e.P?-.015:mx*.12);if(p[2]>mz){p[2]+=(mz-p[2])*.5;oo[2]+=(p[2]-oo[2])*.5}}
          const g=.035+(c0===e.P?.02:0);if(p[2]<o.gr+g)p[2]=o.gr+g;
          // noga pod materiałem: wypycha pas na zewnątrz na swojej wysokości, więc płaszcz układa się na udzie
          for(const[u,sr]of[[1,1],[.5,1.7]]){const q0=c0[0]+(p[0]-c0[0])*u,q1=c0[1]+(p[1]-c0[1])*u,q2=c0[2]+(p[2]-c0[2])*u,ex=e.e[0],ey=e.e[1];
            if(prz<.5)for(const N of NOGI){let lx,ly,r0=0;for(const[a,b,ra,rb]of N){const A=J[a],B=J[b];if(q2<=A[2]+.03&&q2>=B[2]){const t=clamp((A[2]-q2)/(A[2]-B[2]||1e-3),0,1);lx=lerp(A[0],B[0],t);ly=lerp(A[1],B[1],t);r0=lerp(ra,rb,t)*Math.min(1.25,Math.hypot(A[0]-B[0],A[1]-B[1],A[2]-B[2])/(A[2]-B[2]+.02));break}}
              if(!r0)continue;r0=r0*C.k+.012;const dx=lx-q0,dy=ly-q1,tg=Math.abs(-dx*ey+dy*ex),br=dx*ex+dy*ey+r0,w=clamp((r0+.17-tg)/.13,0,1);if(br>0&&w>0&&!(e.B[0]>.09&&br>.3)){const m=Math.min(br,.16)*w*sr*.6;p[0]+=ex*m;p[1]+=ey*m;oo[0]+=ex*m*.92;oo[1]+=ey*m*.92}}}
          const L=Math.hypot(p[0]-c0[0],p[1]-c0[1],p[2]-c0[2])||1e-4,u=clamp(L,mx,mx*C.g)/L;for(let i=0;i<3;i++)p[i]=c0[i]+(p[i]-c0[i])*u}}
      // podkulone nogi: sąsiednie pasy wyrównują się, żeby materiał nie robił ostrych rogów
      if(pk>0)for(const X of['p1','p2']){const c=Z.map((z,k)=>{const l=Z[k?k-1:k][X],r=Z[k<n-1?k+1:k][X];return[0,1,2].map(i=>(l[i]+r[i])/2-z[X][i])});Z.forEach((z,k)=>{const u=pk*(X=='p2'?.34:.16);for(let i=0;i<3;i++){z[X][i]+=c[k][i]*u;z['o'+X[1]][i]+=c[k][i]*u*.9}})}
      for(let kk=0;kk<n*2;kk++){const k=kk%n,a=Z[k],b=Z[(k+1)%n],E=K[k],F=K[(k+1)%n];for(const[p,r,X]of[[a.p1,b.p1,'B'],[a.p2,b.p2,'D']]){const L0=Math.hypot(E[X][0]-F[X][0],E[X][1]-F[X][1])*(C.n||1.25),d=Math.hypot(p[0]-r[0],p[1]-r[1],p[2]-r[2]);if(d>L0){const u=(d-L0)/d*.45;for(let i=0;i<3;i++){const v=(r[i]-p[i])*u;p[i]+=v;r[i]-=v}}}}}
    for(let k=0;k<n;k++){const e=K[k],z=Z[k],F=(a,b)=>{const v=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=Math.hypot(...v)||1;return[v[0]/l,v[1]/l,v[2]/l,l]};const d1=F(e.P,z.p1),d2=F(z.p1,z.p2),s1=F(e.A,e.B),s2=F(e.B,e.D),q1=Q.mul([0,0,0,0],Q.miedzy(Q.rot(Y,s1),d1),Y),q2=Q.mul([0,0,0,0],Q.miedzy(Q.rot(Y,s2),d2),Y);this.mac(NB+k*2,q1,e.P,e.A,d1,d1[3]/s1[3]);this.mac(NB+k*2+1,q2,z.p1,e.B,d2,d2[3]/s2[3])}}
}
/* ---------- rysowanie: WebGL z twardym światłem ---------- */
const kg=document.createElement('canvas');let gx,P1,P2,P3,VA={},cT,cF,SM=2048;
const L1=nor([.72,-.4,.62]),L2=nor([-.8,.42,.42]),L3=nor([.85,-.2,.5]);function nor(v){const l=Math.hypot(...v);return v.map(x=>x/l)}
const krz=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],LX=nor(krz([0,0,1],L1)),LY=krz(L1,LX);
const SKORA=`uniform vec4 K[${(21+24)*3}],uG;uniform float uB;layout(location=0)in vec3 p;layout(location=1)in vec2 mb;layout(location=2)in vec3 n0;layout(location=3)in uvec4 bi;layout(location=4)in vec4 bw;
vec3 poz(out vec3 N){vec3 q=p/1e4,n=n0;if(mb.y>.5){float s=sign(q.y),d=max(0.,abs(q.y)-.75)/.68;vec2 g=(s>0.?uG.xy:uG.zw)*min(uB,1.5);q.y=s*(.75+(abs(q.y)-.75)*uB);q.xz+=g*d*d;n.y-=s*dot(n.xz,g)*2.*d/(.68*max(uB,.2));}vec4 v=vec4(q,1.);vec3 r=vec3(0.);N=vec3(0.);for(int i=0;i<4;i++){int b=int(bi[i])*3;float w=bw[i];r+=w*vec3(dot(K[b],v),dot(K[b+1],v),dot(K[b+2],v));N+=w*vec3(dot(K[b].xyz,n),dot(K[b+1].xyz,n),dot(K[b+2].xyz,n));}return r;}`;
const CIEN=`uniform highp sampler2DShadow uS;uniform vec3 uC;uniform mat3 uL;float cien(vec3 r,float o){vec3 q=(r-uC)*uL;vec3 s=vec3(q.xy/7.,(-q.z)/7.+o)*.5+.5;if(any(lessThan(s.xy,vec2(0.)))||any(greaterThan(s.xy,vec2(1.))))return 1.;float a=0.;for(int i=0;i<4;i++)a+=texture(uS,s+vec3(vec2(i&1,i>>1)-.5,0.)/${SM}.*vec3(1.,1.,0.));return a*.25;}`;
function prog(v,f){const p=gx.createProgram();for(const[t,s]of[[gx.VERTEX_SHADER,v],[gx.FRAGMENT_SHADER,f]]){const h=gx.createShader(t);gx.shaderSource(h,'#version 300 es\nprecision highp float;precision highp int;\n'+s);gx.compileShader(h);if(!gx.getShaderParameter(h,gx.COMPILE_STATUS))throw Error(gx.getShaderInfoLog(h));gx.attachShader(p,h)}gx.linkProgram(p);if(!gx.getProgramParameter(p,gx.LINK_STATUS))throw Error(gx.getProgramInfoLog(p));const u={};for(let i=gx.getProgramParameter(p,gx.ACTIVE_UNIFORMS)-1;i>=0;i--){const n=gx.getActiveUniform(p,i).name.replace('[0]','');u[n]=gx.getUniformLocation(p,n)}return{p,u}}
function glStart(){gx=kg.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true});if(!gx)throw Error('webgl');
  const mat=MO.mat.map(m=>`vec4(${m.map(x=>(+x).toFixed(3)).join()})`).join();
  P1=prog(SKORA+`uniform vec3 uK;uniform vec2 uE;out vec3 vN,vR;flat out int vM;void main(){vec3 N,r=poz(N);vN=N;vR=r;vM=int(mb.x+.5);gl_Position=vec4((r.x-uK.x)*uE.x,(r.z*.99255+r.y*.12187-uK.y)*uE.y,(r.y*.99255-r.z*.12187)*.08,1.);}`,
    CIEN+`in vec3 vN,vR;flat in int vM;out vec4 o;uniform float uA,uF;const vec4 MT[${MO.mat.length}]=vec4[](${mat});const vec3 A=vec3(${L1.map(x=>x.toFixed(4))}),B=vec3(${L2.map(x=>x.toFixed(4))}),C=vec3(${L3.map(x=>x.toFixed(4))});
    float t(float d){float w=max(fwidth(d)*.8,.012);return smoothstep(.09-w,.09+w,d);}
    void main(){vec4 m=MT[vM];vec3 c;if(m.x>.5)c=m.yzw;else{vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;float a=dot(N,A),l=m.y*(m.y<.2?.62:1.)*(1.46*t(a)*cien(vR,-.004-.006*(1.-clamp(a,0.,1.)))+4.4*t(dot(N,B))+1.27*t(dot(N,C)));l=l<.0031?l*12.92:1.055*pow(min(l,1.),.41667)-.055;float x=clamp((l-.05)/.72,0.,1.);x=x<.5?.5*pow(2.*x,1.35):1.-.5*pow(2.*(1.-x),1.35);if(m.w>1.5){float d=dot(N,vec3(.2,-.83,.52))-(m.w>2.5?.5:0.);x=max(.36,max(.98*t(d-.4),.7*t(d-.12)));}if(m.z>1.){vec3 h=normalize(vec3(0.,-1.,.12)+B);x=max(x,smoothstep(.9,.93,dot(N,normalize(vec3(0.,-1.,.12)+A))));}c=vec3(x);}
    c=mix(c,vec3(1.),uF);o=vec4(c*uA,uA);}`);
  P2=prog(SKORA+`uniform vec3 uC;uniform mat3 uL;void main(){vec3 N,r=poz(N);vec3 q=(r-uC)*uL;gl_Position=vec4(q.xy/7.,-q.z/7.,1.);}`,`void main(){}`);
  P3=prog(`uniform vec3 uK;uniform vec2 uE;out vec3 vR;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;vR=vec3(uK.x+c.x*1.1/uE.x,c.y*3.,0.);gl_Position=vec4((vR.x-uK.x)*uE.x,(vR.y*.12187-uK.y)*uE.y,.9,1.);}`,CIEN+`in vec3 vR;out vec4 o;void main(){float s=1.-cien(vR,-.002);o=vec4(0.,0.,0.,s*.62);}`);
  const vb=gx.createBuffer();gx.bindBuffer(gx.ARRAY_BUFFER,vb);gx.bufferData(gx.ARRAY_BUFFER,MB,gx.STATIC_DRAW);
  for(const k in MO.m){const m=MO.m[k],a=VA[k]=gx.createVertexArray();gx.bindVertexArray(a);gx.bindBuffer(gx.ARRAY_BUFFER,vb);const S=20;gx.vertexAttribPointer(0,3,gx.SHORT,false,S,m.v);gx.vertexAttribPointer(1,2,gx.UNSIGNED_BYTE,false,S,m.v+6);gx.vertexAttribPointer(2,3,gx.BYTE,true,S,m.v+8);gx.vertexAttribIPointer(3,4,gx.UNSIGNED_BYTE,S,m.v+12);gx.vertexAttribPointer(4,4,gx.UNSIGNED_BYTE,true,S,m.v+16);for(let i=0;i<5;i++)gx.enableVertexAttribArray(i);const ib=gx.createBuffer();gx.bindBuffer(gx.ELEMENT_ARRAY_BUFFER,ib);gx.bufferData(gx.ELEMENT_ARRAY_BUFFER,new Uint8Array(MB,m.i,m.ni*2),gx.STATIC_DRAW)}
  cT=gx.createTexture();gx.bindTexture(gx.TEXTURE_2D,cT);gx.texStorage2D(gx.TEXTURE_2D,1,gx.DEPTH_COMPONENT24,SM,SM);for(const[a,b]of[[gx.TEXTURE_MIN_FILTER,gx.LINEAR],[gx.TEXTURE_MAG_FILTER,gx.LINEAR],[gx.TEXTURE_COMPARE_MODE,gx.COMPARE_REF_TO_TEXTURE],[gx.TEXTURE_COMPARE_FUNC,gx.LEQUAL],[gx.TEXTURE_WRAP_S,gx.CLAMP_TO_EDGE],[gx.TEXTURE_WRAP_T,gx.CLAMP_TO_EDGE]])gx.texParameteri(gx.TEXTURE_2D,a,b);
  cF=gx.createFramebuffer();gx.bindFramebuffer(gx.FRAMEBUFFER,cF);gx.framebufferTexture2D(gx.FRAMEBUFFER,gx.DEPTH_ATTACHMENT,gx.TEXTURE_2D,cT,0);gx.drawBuffers([gx.NONE]);gx.readBuffer(gx.NONE)}
/* L: [{c:Cialo, al, bi}], x środek kadru w metrach, sr środek w pionie, W/H w metrach */
function glRysuj(L,x,sr,w,h,cien=1){const G=gx,LM=new Float32Array([LX[0],LX[1],LX[2],LY[0],LY[1],LY[2],L1[0],L1[1],L1[2]]),C=[x,0,1.5];
  const cia=(P,c)=>{G.uniform4fv(P.u.K,c.M);G.uniform1f(P.u.uB,c.ost*c.sk);G.uniform4fv(P.u.uG,c.gie);G.bindVertexArray(VA[c.k]);G.drawElements(G.TRIANGLES,MO.m[c.k].ni,G.UNSIGNED_SHORT,0)};
  G.enable(G.DEPTH_TEST);G.disable(G.BLEND);G.depthMask(true);G.bindFramebuffer(G.FRAMEBUFFER,cF);G.viewport(0,0,SM,SM);G.clear(G.DEPTH_BUFFER_BIT);G.useProgram(P2.p);G.uniform3fv(P2.u.uC,C);G.uniformMatrix3fv(P2.u.uL,false,LM);for(const o of L)if(o.al>.4)cia(P2,o.c);
  G.bindFramebuffer(G.FRAMEBUFFER,null);G.viewport(0,0,kg.width,kg.height);G.clearColor(0,0,0,0);G.clear(G.COLOR_BUFFER_BIT|G.DEPTH_BUFFER_BIT);G.activeTexture(G.TEXTURE0);G.bindTexture(G.TEXTURE_2D,cT);G.enable(G.BLEND);G.blendFunc(G.ONE,G.ONE_MINUS_SRC_ALPHA);
  const ust=P=>{G.useProgram(P.p);G.uniform1i(P.u.uS,0);G.uniform3fv(P.u.uC,C);G.uniformMatrix3fv(P.u.uL,false,LM);G.uniform3f(P.u.uK,x,sr,0);G.uniform2f(P.u.uE,2/w,2/h)};
  if(cien){ust(P3);G.depthMask(false);G.bindVertexArray(null);G.drawArrays(G.TRIANGLE_STRIP,0,4);G.depthMask(true)}
  ust(P1);for(const o of L){G.uniform1f(P1.u.uA,o.al);G.uniform1f(P1.u.uF,o.bi?1:0);cia(P1,o.c)}}

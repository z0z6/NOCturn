"""Sprawdza rzeczy, których autopilot nie widzi: wiązkę, celowanie, ostrza, frakcje, konta i zapisy.
Użycie: python3 testy/test_funkcji.py [katalog na zrzuty ekranu]"""
import subprocess,sys,os,time,json
from playwright.sync_api import sync_playwright
G=os.path.dirname(os.path.abspath(__file__))+'/../gra'; Z=sys.argv[1] if len(sys.argv)>1 else None; bledy=[]
srv=subprocess.Popen([sys.executable,'-m','http.server','8126','-d',G],stdout=-3,stderr=-3); time.sleep(.6)
def ok(n,w,op=''):
    print(('  ok  ' if w else 'ŹLE   ')+n,op if not w or op else ''); w or bledy.append(n+' '+str(op))
SC="""window.kr=n=>{for(let i=0;i<n;i++)krok(1/60)};window.sc=(po,x,L,pk=[])=>{poziom(po);stan=nowy();stan.nr='t';tryb='gra';stan.pl.x=x;stan.kx=x+1;stan.fala=9;stan.wyb=99;stan.pk=pk;kr(20);for(const[k,d]of L){dodaj(k,x+d);const e=stan.wr[stan.wr.length-1];e.oc=-1;e.cd=9;if(!e.T.lata)gra(e,'garda')}stan.kol=[];stan.rada=null;stan.pl.en=100};
/* odchyłka wiązki od przedramienia: kąt w stopniach i odległość początku od osi łokieć-nadgarstek w cm */
window.os=()=>stan.wi.filter(b=>b.reka!=null).map(b=>{const J=stan.pl.c.J,q=k=>[J[k][0],J[k][2]*.99255+J[k][1]*.12187],a=q(b.reka?11:7),c=q(b.reka?12:8),w=stan.pl.c.wylot(b.reka),r=Math.atan2(c[1]-a[1],c[0]-a[0]),s=Math.atan2(w.dz,w.dx);const l=Math.hypot(c[0]-a[0],c[1]-a[1]);return{kat:Math.abs(Math.atan2(Math.sin(r-s),Math.cos(r-s)))*57.3,cm:100*Math.abs((w.x-a[0])*(c[1]-a[1])-(w.z-a[1])*(c[0]-a[0]))/l,kier:Math.sign(w.dx),st:s*57.3}})"""
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':1280,'height':720}); g=c.new_page(); g.set_default_timeout(120000); g.on('pageerror',lambda e:bledy.append('wyjątek: '+(e.stack or str(e))[:400]))
        c.route('**fonts*/**',lambda r:r.abort()); start=lambda:(g.goto('http://localhost:8126/index.html',wait_until='commit'),g.wait_for_selector('#s2',state='visible')); start(); ev=lambda s:g.evaluate('()=>{'+s+'}'); foto=lambda n:Z and g.screenshot(path=f'{Z}/{n}.jpg',type='jpeg',quality=88)
        foto('tytul'); ok('bez zapisu nie ma „Kontynuuj”',g.is_hidden('#s0'))
        # ---- konta
        g.click('#s4'); g.fill('#kn','Ada'); g.fill('#kp2','12'); g.click('#kf button'); g.wait_for_function("()=>$('kb2').textContent"); ok('za krótki PIN odrzucony','od 4 do 8' in g.text_content('#kb2'))
        g.fill('#kp2','4821'); g.click('#kf button'); g.wait_for_function("()=>konto.imie=='Ada'"); ok('konto z PIN-em nie trzyma go jawnie','4821' not in ev("return localStorage.getItem(KLUCZ)"))
        g.wait_for_selector('#kt',state='hidden'); g.click('#s2'); g.wait_for_function("()=>tryb=='gra'"); ev(SC+";petla=()=>{}")
        # ---- wiązka
        for n,s in dict(prawo="sc(0,20,[])",lewo="sc(0,20,[]);stan.pl.f=-1;kr(20)").items():
            r=ev(s+";bufor('wiazka');kr(13);const a=os();kr(6);return [a,os()]"); ok(f'wiązka w osi przedramienia ({n})',len(r[0])==1 and all(q['kat']<.01 and q['cm']<.01 for w in r for q in w),r)
        r=ev("sc(0,20,[['org',4]]);const h=stan.wr[0].hp;bufor('wiazka');kr(16);return h-stan.wr[0].hp"); ok('wiązka rani kroczącego',r>0,r)
        r=ev("sc(2,30,[['dron',2.2],['org',6]]);bufor('wiazka');kr(13);return [stan.pl.cele.find(Boolean)?.k,os()[0].st]"); ok('kroczący ma pierwszeństwo przed bliższym dronem',r[0]=='org',r)
        r=ev("sc(2,30,[['dron',3.5]]);const d=stan.wr[0];bufor('wiazka');kr(13);return [d.hp<TYP.dron.hp,os()[0].st]"); ok('bez kroczących: strzał prosto w drona',r[0] and r[1]>10,r); ev('rysuj()'); foto('dron')
        r=ev("sc(2,30,[['dron',2.5],['org',30]]);bufor('wiazka');kr(13);return stan.pl.cele.find(Boolean)?.k"); ok('kroczący poza ekranem się nie liczy',r=='dron',r)
        r=ev("sc(2,30,[['dron',-3.5]]);const d=stan.wr[0];bufor('wiazka');kr(13);return [stan.pl.f,d.hp<TYP.dron.hp]"); ok('obrót do drona za plecami',r==[-1,True],r)
        # ---- podwójna wiązka
        r=ev("sc(0,20,[],['wiazka2']);bufor('wiazka');kr(16);const J=stan.pl.c.J;return {o:os(),stopy:Math.abs(J[15][0]-J[19][0]),rece:Math.abs(J[8][0]-J[12][0]),vx:Math.abs(stan.pl.vx)}"); ok('podwójna wiązka: obie w osi ramion i w przeciwne strony',len(r['o'])==2 and sorted(q['kier'] for q in r['o'])==[-1,1] and all(q['kat']<.01 and q['cm']<.01 for q in r['o']),r); ok('podwójna wiązka: szeroki rozkrok, ręce rozłożone, bez poślizgu',r['stopy']>.6 and r['rece']>1.2 and r['vx']<.1,r); ev('rysuj()'); foto('podwojna')
        r=ev("sc(2,46,[['dron',3.2],['org',-3]],['wiazka2']);const[d,o]=stan.wr,a=d.hp,b=o.hp;bufor('wiazka');kr(16);return [a-d.hp,b-o.hp]"); ok('podwójna wiązka trafia po obu stronach',min(r)>0,r)
        # ---- ostrza
        r=ev("sc(0,20,[]);const c=stan.pl.c;stan.pl.bj=9;kr(40);const s=Math.min(...[0,2].map(i=>Math.hypot(c.gie[i],c.gie[i+1])));let m=0;bufor('cios');for(let i=0;i<24;i++){kr(1);m=Math.max(m,Math.hypot(c.gie[0],c.gie[1]),Math.hypot(c.gie[2],c.gie[3]))}rysuj();return [s,m]"); ok('ostrza zakrzywione w spoczynku i mocniej w ciosie',.06<r[0]<.16 and r[1]>r[0]*1.5,r)
        r=ev("const o={a:'wir',t:0,nr:1,x:0,y:0,z:0,f:1,on:1,gr:0},c=new Cialo('boh');c.ost=1;for(let i=0;i<18;i++){o.t=i/60;c.krok(o,1/60)}return [...c.gie]"); ok('ostrza zaginają się ku dłoni i zagarniają',abs(r[0])<.01 and abs(r[2])<.01 and max(r[1],r[3])<-.12,r)
        # ---- frakcje
        r=ev("sc(0,30,[['lac',4],['org',2]]);const[l,o]=stan.wr,h=o.hp;trafienie(o,20,{});const a=h-o.hp;kr(20);l.hp=0;const h2=o.hp;trafienie(o,20,{});return [a,h2-o.hp]"); ok('Łącznik osłania sojusznika',r[0]<r[1]*.6,r)
        r=ev("sc(4,30,[['cen',3]]);const e=stan.wr[0];gra(e,'czar');e.o=0;kr(75);K.p=1;const x=stan.pl.x;kr(20);K.p=0;return [stan.pl.odw>0,stan.pl.x-x]"); ok('Cenzor odwraca kierunki',r[0] and r[1]<-.2,r)
        r=ev("sc(4,30,[['zar',4]]);const e=stan.wr[0];e.co='chwyt';e.o=0;gra(e,'czar');kr(60);const z=stan.pl.zn;let n=0;while(stan.pl.zn>0&&n<40){bufor('cios');kr(4);n++}return [z,n,stan.pl.hp]"); ok('Zarządca zniewala, a klawisze uwalniają',r[0]>1 and r[1]<16 and r[2]>50,r)
        r=ev("sc(1,30,[['trn',5]]);const e=stan.wr[0];gra(e,'szarza');e.cz=0;e.ud=0;let h=stan.pl.hp;kr(75);return h-stan.pl.hp"); ok('Taran trafia szarżą',r>10,r)
        r=ev("sc(3,30,[['plu',1.2],['org',2.2]]);const[p,o]=stan.wr,h=o.hp;trafienie(p,999,{m:1});kr(3);return [stan.kal.length,h-o.hp]"); ok('Plujka wybucha i zostawia kałużę',r[0]==1 and r[1]>0,r)
        r=ev("sc(0,30,[['cien',4]]);const e=stan.wr[0];gra(e,'znika');e.cz=0;e.o=0;stan.pl.f=1;kr(34);return [e.x<stan.pl.x,e.al]"); ok('Cień pojawia się za plecami',r[0],r)
        r=ev("sc(0,33,[['cien',4]]);const p=stan.pl,e=stan.wr[0];p.x=33;p.z=2.55;p.on=1;gra(e,'znika');e.cz=0;e.o=0;kr(34);const z=e.z,h=p.hp;kr(70);const t=h-p.hp;let m=9;for(let i=0;i<200;i++){kr(1);m=Math.min(m,e.z)}return [z,t,m]"); ok('Cień tnie na platformie i zeskakuje',r[0]>2 and r[1]>0 and r[2]<.2,r)
        # ---- zapisy
        r=ev("graj();tryb='gra';etap(2);const a=stan;stan=nowy();stan.nr=a.nr;stan.pl.x=27;stan.pl.hp=63;stan.fala=1;stan.wyb=1;stan.pok=17;stan.czas=333;stan.pk=['dlugie','skora'];wez;tryb='wybor';wyT=-9999;stan.oferta=['grom'];wez('grom');return [konto.auto?.po,konto.auto?.f,konto.auto?.pk.length,konto.auto?.im.length>500]"); ok('autozapis po wyborze wspomnienia',r==[2,1,3,True],r)
        g.keyboard.press('p'); g.wait_for_selector('#zp',state='visible'); g.locator('#zl li').nth(1).get_by_text('Zapisz').click(); foto('zapis'); ok('zapis w miejscu 1',ev("return konto.sloty[0]?.po")==2); g.keyboard.press('p')
        start(); ok('po odświeżeniu konto z PIN-em jest zamknięte',ev("return konto.id")=='gosc'); g.click('#s4'); foto('konta'); g.fill('#kl input','0000'); g.click('#kl .gl'); g.wait_for_function("()=>$('kb2').textContent"); ok('zły PIN nie wpuszcza',ev("return konto.id")=='gosc' and 'Zły PIN' in g.text_content('#kb2'))
        g.fill('#kl input','4821'); g.click('#kl .gl'); g.wait_for_function("()=>konto.imie=='Ada'"); ok('„Kontynuuj” pokazuje miejsce',g.is_visible('#s0') and 'Dachy' in g.text_content('#s0')); foto('tytul2')
        g.click('#s0'); g.wait_for_function("()=>tryb=='gra'"); r=ev("return [PO.n,stan.fala,stan.wyb,stan.pk,Math.round(stan.pl.hp),stan.pok,Math.floor(stan.czas)]"); ok('wczytana gra jest taka sama',r[:4]==['Dachy',1,1,['dlugie','skora','grom']] and r[5:]==[17,333],r)
        ev("zapiszSlot(2)"); 
        with g.expect_download() as d: ev("oknoZapisu();$('ze').click()")
        f='/tmp/nocturn_zapis.json'; d.value.save_as(f); j=json.load(open(f)); ok('plik zapisu bez PIN-u',j['konto']['pin'] is None and j['konto']['sloty'][0]['po']==2)
        g.set_input_files('#zf',f); g.wait_for_function("()=>konto.imie=='Ada 2'"); ok('zapis z pliku tworzy konto z zapisami',ev("return konto.sloty[0].po==2&&konto.auto.pk.length==3")); open(f,'w').write('{"gra":"inna"}'); ev("oknoZapisu()"); g.set_input_files('#zf',f); g.wait_for_timeout(200); ok('obcy plik odrzucony',ev("return konto.imie")=='Ada 2'); os.remove(f)
        # ---- rozdziały i pioruny
        r=ev("return [ROZDZIALY.length,ROZDZIALY.every(r=>r.s.length==5),ROZDZIALY[0].n,ETAPY.length,ETAPY.map((e,i)=>{etap(i);return FALE.every(f=>f[1].every(k=>TYP[k]))}).every(Boolean)]"); ok('10 rozdziałów po 5 starć, wszyscy przeciwnicy istnieją',r==[10,True,'Ups! Nie tędy droga',50,True],r)
        r=ev("return [4,19,34,49].map(i=>ETAPY[i].m)"); ok('rozdziały 4, 7 i 10 kończą się na dachu',r==[4,6,6,6],r)
        r=ev("WIE=null;stan=nowy();tryb='gra';etap(4);wyborWiezy();const n=$('wwl').children.length;ustawWieze('ZAR');KA=null;$('kr').hidden=true;tryb='gra';return [n,WIE,[5,20,35].map(i=>wieza(i))]"); ok('wybór wieżowca ustawia kolejność',r==[3,['ZAR','ORG','SP'],['ZAR','ORG','SP']],r)
        for e,m in((19,38),(34,61),(49,100)):
            r=ev("WIE=[...NAJ];odEtapu(%d,50,3);stan.fala=stan.wyb=3;stan.pl.x=53.6;let m=0,i=0;for(;i<900&&tryb=='gra';i++){krok(1/60);m=Math.max(m,stan.grom?.moc||0)}rysuj();const t=tryb;KA=null;$('kr').hidden=$('pa').hidden=true;tryb='gra';return [Math.round(m),t]"%e); ok(f'dach {(19,34,49).index(e)+1}: piorun {m}%',r==[m,'panel' if m==100 else 'karta'],r)
        r=ev("return [poprawny({v:1,po:2,x:20,f:1,pk:[]}),(z=>poprawny(z)&&[z.v,z.po,z.wie.length])({v:1,po:5,x:20,f:1,pk:[]})]"); ok('stare zapisy nadal działają',r[0] and r[1]==[2,9,3],r)
        r=ev("return NAPISY.every((n,i)=>n[1]>n[0]&&(!i||n[0]>=NAPISY[i-1][1]))"); ok('napisy lektora nie nachodzą na siebie',r)
        # ---- pad: udawany kontroler, prawdziwa pętla gry
        start(); g.evaluate("""()=>{window.GP=null;navigator.getGamepads=()=>[GP];window.nowyPad=(id,mapping,b,a)=>{GP={id,mapping,index:0,connected:true,axes:a,buttons:Array.from({length:b},()=>({pressed:false,value:0})),vibrationActuator:{playEffect:(t,o)=>(window.WIB=(window.WIB||0)+1,Promise.resolve())}};dispatchEvent(new GamepadEvent('gamepadconnected',{gamepad:null}))};const st=GamepadEvent;}""")
        g.evaluate("""()=>{window.nowyPad=(id,mapping,b,a)=>{GP={id,mapping,index:0,connected:true,axes:a,buttons:Array.from({length:b},()=>({pressed:false,value:0})),vibrationActuator:{playEffect:()=>(window.WIB=(window.WIB||0)+1,Promise.resolve())}};const e=new Event('gamepadconnected');e.gamepad=GP;dispatchEvent(e)};
          window.kl=(...n)=>GP.buttons.forEach((b,i)=>{b.pressed=n.includes(i);b.value=+b.pressed});window.kP=n=>{for(let i=0;i<n;i++){padKrok(1/60);if(tryb=='gra'&&!oknoP())krok(1/60)}};window.wc=(...n)=>{kl(...n);kP(2);kl();kP(3)};petla=()=>{}}""")
        X="nowyPad('Xbox 360 Controller (XInput STANDARD GAMEPAD)','standard',17,[0,0,0,0]);"
        r=ev(X+"kP(2);const a=PAD.on;kl(13);kP(2);kl();kP(20);const f=document.activeElement.id;PAD.zakaz=0;$('s2').focus();wc(0);return [a,PAD.on,f!='',tryb,getComputedStyle($('fp')).display]"); ok('pad: menu i start gry',r==[0,1,True,'gra','flex'],r)
        r=ev("graj();stan.fala=stan.wyb=9;GP.axes[0]=.42;kP(60);const w=[stan.pl.a,+stan.pl.vx.toFixed(1)];GP.axes[0]=.7;kP(60);const s=stan.pl.vx;GP.axes[0]=1;kP(60);const b=stan.pl.vx;GP.axes[0]=.1;kP(60);return [w,s,b,stan.pl.vx]"); ok('gałka: spacer, bieg, szybki bieg, stop',r[0][0]=='kroczy' and r[0][1]<1.6 and 2.5<r[1]<r[2]-.4 and r[2]>4.7 and abs(r[3])<.1,r)
        r=ev("const q={};for(const[n,i,a]of[['skok',0,''],['cios',2,''],['podrzut',3,''],['wiazka',7,'promien'],['wiazka2',5,'promien'],['unik',1,'slizg'],['uklon',11,'uklon']]){graj();stan.pl.en=100;kP(10);kl(i);kP(5);q[n]=stan.pl.a;kl();kP(2)}graj();kP(5);kl(6);kP(10);q.blok=stan.pl.blk;GP.axes[0]=1;kP(10);q.blok2=stan.pl.blk;kl();GP.axes[0]=0;kP(5);q.po=stan.pl.blk;return q"); ok('przyciski w walce',r['skok']!='stoi' and r['cios'] not in('stoi','garda') and r['podrzut'] not in('stoi','garda') and r['wiazka']==r['wiazka2']=='promien' and r['unik']=='slizg' and r['uklon']=='uklon' and [r['blok'],r['blok2'],r['po']]==[1,1,0],r)
        r=ev("graj();kP(5);GP.axes[2]=1;kP(4);GP.axes[2]=0;const a=[stan.pl.a,stan.pl.f];kP(60);GP.axes[2]=-1;kP(4);GP.axes[2]=0;return [a,[stan.pl.a,stan.pl.f]]"); ok('prawa gałka: unik w obie strony',r==[['slizg',1],['slizg',-1]],r)
        r=ev("graj();kP(5);wc(9);const a=!$('op').hidden;kP(12);const f=document.activeElement.id;PAD.zakaz=0;wc(1);const b=$('op').hidden;wc(8);const c=!$('ko').hidden,t=$('ks').textContent.includes('J')||!$('ks').textContent.includes('X');PAD.zakaz=0;wc(1);return [a,f,b,c,t,$('ko').hidden]"); ok('pad: pauza, lista ciosów i powrót',r==[True,'oz',True,True,False,True],r)
        r=ev("graj();stan.fala=stan.wyb=0;wybor();kP(3);const f=document.activeElement.dataset.p;wc(0);const za=tryb;wyT-=9999;PAD.zakaz=0;kl(15);kP(2);kl();kP(3);const g2=document.activeElement.dataset.p;wc(0);return [f!=g2,za,tryb,stan.pk.at(-1)==g2]"); ok('pad: wspomnienie, przypadkowe A nic nie wybiera',r==[True,'wybor','gra',True],r)
        r=ev("graj();window.WIB=0;wstrzas(10);return WIB"); ok('wibracje przy uderzeniu',r==1,r)
        r=ev("graj();oknoKont(1);kP(3);$('kn').value='';$('kn').focus();PAD.zakaz=0;wc(0);const o=!$('kx').hidden;for(const z of ['a','d','a'])znakP(z);PAD.zakaz=0;kP(1);wc(1);const v=$('kn').value;kP(3);const f=document.activeElement.id;oknoKont(0);return [o,v,$('kx').hidden,f]"); ok('klawiatura ekranowa na padzie',r==[True,'Ada',True,'kn'],r)
        r=ev("graj();kP(3);GP.axes[0]=1;kP(5);const e=new Event('gamepaddisconnected');e.gamepad=GP;GP=null;dispatchEvent(e);padKrok(1/60);return [K.p,!$('op').hidden]"); ok('odłączenie pada zatrzymuje grę',r==[0,True],r)
        r=ev("""nowyPad('USB Gamepad (Vendor: 0079 Product: 0006)','',12,[0,0,0,0,0,0,0,0,0,0]);$('op').hidden=true;graj();kP(3);GP.axes[9]=1.2857;kP(3);kl(2);kP(4);const sk=stan.pl.a;kl();kP(60);GP.axes[9]=5/7;kP(40);const lewo=stan.pl.vx;GP.axes[9]=1.2857;kP(30);
          oknoPada(1);uczP();const poka=(f,g)=>{kP(20);f();kP(3);g();kP(3)},os=(i,v)=>poka(()=>GP.axes[i]=v,()=>GP.axes[i]=i==9?1.2857:0),pr=i=>poka(()=>kl(i),()=>kl());os(0,-1);os(0,1);os(1,-1);os(1,1);for(const i of[0,3,1,7,6,2,10,8,9])pr(i);const u=ustP().uk[kluczP(GP)],kon=!PAD.ucz;PAD.zakaz=0;oknoPada(0);graj();kP(5);kl(0);kP(4);const sk2=stan.pl.a;kl();return [sk,lewo<-3,kon,u.skok[0],u.cios[0],u.wiazka[0],u.lewo[0],sk2,localStorage.getItem(KLUCZ).includes('0079')]"""); ok('zwykły pad USB: układ domyślny, krzyżak i ustawianie przycisków',r[1:7]==[True,True,'b0','b3','b7','a0-'] and r[0]==r[7]!='stoi' and r[8],r)
        r=ev("return [nowyPad('Microsoft X-Box 360 pad','',11,[0,0,-1,0,0,-1,0,0]),graj(),kP(3),GP.axes[5]=1,stan.pl.en=100,kP(5),stan.pl.a,GP.axes[5]=-1,kP(60),GP.axes[6]=1,kP(40),stan.pl.vx>3].filter((_,i)=>i==6||i==11)"); ok('pad X360 bez układu standardowego: spust i krzyżak',r==['promien',True],r)
        if Z: ev("oknoPada(1);kl(2);GP.axes[0]=.8;kP(2)"); foto('pad'); ev("kl();GP.axes[0]=0;kP(2);uczP()"); foto('pad_uczenie')
        ev("koniecUczenia();oknoPada(0)")
        b.close()
finally: srv.kill()
print('OK' if not bledy else 'BŁĘDY:\n'+'\n'.join(bledy)); sys.exit(bool(bledy))

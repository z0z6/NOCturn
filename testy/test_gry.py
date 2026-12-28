"""Autopilot przechodzi całą grę: 10 rozdziałów po 5 starć. Wymaga: pip install playwright && playwright install chromium
Użycie: python3 testy/test_gry.py [od] [do]   numery starć od 1 do 50; bez nich cała gra
Autopilot jest leczony, gdy ma mniej niż 25 życia, więc test sprawdza działanie gry, a nie trudność."""
import subprocess,sys,os,time
from playwright.sync_api import sync_playwright
G=os.path.dirname(os.path.abspath(__file__))+'/../gra'; N=1; OD=int(sys.argv[1])-1 if len(sys.argv)>1 else 0; DO=int(sys.argv[2])-1 if len(sys.argv)>2 else 49; bledy=[]
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','-d',G],stdout=-3,stderr=-3); time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1280,'height':720}); g.set_default_timeout(300000)
        g.on('pageerror',lambda e:bledy.append(e.stack[:400])); g.route('**fonts*/**',lambda r:r.abort()); g.goto('http://localhost:8123/index.html',wait_until='commit'); g.wait_for_selector('#s2',state='visible')
        g.evaluate("()=>{petla=()=>{}}")   # pętla stoi, czas liczy test
        for i in range(N):
            r=g.evaluate("""([od,do_])=>{WIE=od>4?[...NAJ]:null;stan.pk=[];if(od)odEtapu(od);else graj();demo=1;let i=0,leczen=0;const etapy=[];
              const nowe=()=>{etapy.push(ETAP+1);if(ETAP==4&&!WIE)WIE=[...NAJ];stan.auto=null;druga(0);tryb='gra'};
              for(;i<60*900*10&&(tryb=='gra'||tryb=='karta')&&ETAP<=do_;i++){
                if(tryb=='karta'){nowe();continue}
                krok(1/60);
                if(stan.auto&&!stan.auto.po&&stan.pl.x>=ROG&&stan.pl.on&&stan.pl.a=='bieg')nowe();
                if(tryb=='gra'&&stan.pl.hp<25){stan.pl.hp=60;leczen++}
                if(!isFinite(stan.pl.c.J[4][2]))return {blad:'NaN w szkielecie',ETAP};
                if(stan.pl.x<LEWO()-.01)return {blad:'bohater poza planszą',ETAP}}
              return {etapy:etapy.join(' '),ETAP,tryb,sekundy:i/60|0,pokonani:stan.pok,wspomnienia:stan.pk.length,leczen}}""",[OD,DO])
            print(r)
            if r.get('blad') or (r['tryb']!='panel' if DO>=49 else r['ETAP']<=DO): bledy.append(f'przebieg {i+1}: gra nie dobiegła końca')
        b.close()
finally: srv.kill()
print('OK' if not bledy else 'BŁĘDY:\n'+'\n'.join(bledy)); sys.exit(bool(bledy))

"""Autopilot przechodzi wszystkie poziomy. Wymaga: pip install playwright && playwright install chromium
Użycie: python3 testy/test_gry.py [liczba przebiegów]
Autopilot jest leczony, gdy ma mniej niż 25 życia, więc test sprawdza działanie gry, a nie trudność."""
import subprocess,sys,os,time
from playwright.sync_api import sync_playwright
G=os.path.dirname(os.path.abspath(__file__))+'/../gra'; N=int(sys.argv[1]) if len(sys.argv)>1 else 1; bledy=[]
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','-d',G],stdout=-3,stderr=-3); time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1280,'height':720}); g.set_default_timeout(300000)
        g.on('pageerror',lambda e:bledy.append(e.stack[:400])); g.route('**fonts*/**',lambda r:r.abort()); g.goto('http://localhost:8123/index.html',wait_until='commit'); g.wait_for_selector('#s2',state='visible')
        g.evaluate("()=>{petla=()=>{}}")   # pętla stoi, czas liczy test
        for i in range(N):
            r=g.evaluate("""()=>{graj();demo=1;let i=0,leczen=0;const etapy=[];
              for(;i<60*900&&tryb=='gra';i++){krok(1/60);
                if(stan.auto&&!stan.auto.po&&stan.pl.x>=ROG&&stan.pl.on&&stan.pl.a=='bieg'){etapy.push(PO.n||'Ulica');druga(0)}
                if(tryb=='gra'&&stan.pl.hp<25){stan.pl.hp=60;leczen++}
                if(!isFinite(stan.pl.c.J[4][2]))return {blad:'NaN w szkielecie'};
                if(stan.pl.x<LEWO()-.01)return {blad:'bohater poza planszą'}}
              return {etapy,ostatni:PO==POZ[POZ.length-1],tryb,sekundy:i/60|0,pokonani:stan.pok,wspomnienia:stan.pk.length,leczen}}""")
            print(r)
            if r.get('blad') or not r['ostatni'] or r['tryb']!='panel': bledy.append(f'przebieg {i+1}: gra nie dobiegła końca')
        b.close()
finally: srv.kill()
print('OK' if not bledy else 'BŁĘDY:\n'+'\n'.join(bledy)); sys.exit(bool(bledy))

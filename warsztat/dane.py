"""Ruch i modele -> jeden plik dla gry. Uruchom po każdej zmianie ruchy.py albo modele.py"""
import base64,json,os,shutil
R=os.path.dirname(os.path.abspath(__file__))+'/ruch/'; G=R+'../../gra/'; b=lambda n:base64.b64encode(open(R+n,'rb').read()).decode()
for n in('ruch.json','modele.json'): shutil.copy(R+n,G+n)
json.dump(dict(ruch=b('ruch.bin'),modele=b('modele.bin')),open(G+'dane.json','w')); print('dane.json',os.path.getsize(G+'dane.json'))

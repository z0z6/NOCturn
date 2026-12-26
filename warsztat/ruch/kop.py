import sys; from ruchy import *
for a in sys.argv[1:]:
    try: Q,R,low=dane(a)
    except Exception as e: print(a,'brak',e); continue
    Q=norm(GF(ciag(Q),1.2,axis=0)); J=fk(Q); f=rot(Q[:,0],np.array([1.,0,0])); yaw=np.unwrap(np.arctan2(f[:,1],f[:,0])); up=rot(Q[:,2],np.array([0,0,1.]))[:,2]; print(a,len(Q),'obrót razem %.1f'%(yaw.max()-yaw.min()),'min pion %.2f'%up.min(),'wys %.2f'%(R[:,2].max()-R[:,2].min()))
    for n,b in(('stL',15),('stP',19),('rL',8),('rP',12)):
        w=J[:,b]; v=GF(np.linalg.norm(np.gradient(w,axis=0),axis=1)*120,3); th=5.2 if n[0]=='s' else 5.5; pk=[i for i in range(20,len(v)-20) if v[i]>th and v[i]==v[max(0,i-40):i+40].max()]
        print('  ',n,[(i,'v%.0f'%v[i],'z%.2f'%w[min(len(w)-1,i+8),2],'r%.2f'%np.linalg.norm(w[min(len(w)-1,i+8),:2]),'ob%.1f'%(yaw[min(len(v)-1,i+30)]-yaw[max(0,i-30)])) for i in pk[:7]])

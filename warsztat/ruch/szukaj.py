import sys; from ruchy import *

for a in sys.argv[1:]:
    Q,R,low=dane(a); Q=norm(GF(ciag(Q),1.2,axis=0)); J=fk(Q); print(a,len(Q))
    for n,b in(('L',8),('R',12)):
        w=J[:,b]; v=np.linalg.norm(np.gradient(w,axis=0),axis=1)*120; v=GF(v,3); pk=[i for i in range(30,len(v)-30) if v[i]>3.6 and v[i]==v[max(0,i-35):i+35].max()]
        for i in pk:
            f=rot(Q[i,0],np.array([1.,0,0])); yw=np.arctan2(f[1],f[0]); k=lambda t:rot(yq(-yw),J[t,b])
            A,B,C=k(max(0,i-18)),k(i),k(min(len(v)-1,i+14)); print(' ',n,i,'v%.1f'%v[i],'przed',A.round(2),'w',B.round(2),'po',C.round(2))

import sys; from ruchy import *
korekta()
for a in sys.argv[1:]:
    Q,R,low=dane(a); Q=norm(GF(ciag(Q),1.2,axis=0)); J=fk(Q); v=np.linalg.norm(np.gradient(J[:,[8,12,2,15,19]]+(R-R[:1])[:,None]*[1,1,0],axis=0),axis=2).max(1)*120; w=70; s=np.convolve(v,np.ones(w)/w,'valid'); used=[]
    for i in np.argsort(s):
        if all(abs(i-u)>90 for u in used):
            used.append(i); t=i+w//2; f=rot(Q[t,0],np.array([1.,0,0])); y=yq(-np.arctan2(f[1],f[0])); print(a,i,i+w,'v%.2f'%s[i],'L',rot(y,J[t,8]).round(2),'P',rot(y,J[t,12]).round(2),'stopy',rot(y,J[t,15]-J[t,19]).round(2))
            if len(used)>6: break

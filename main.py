import os
# Kruskal: sort edges by weight, union-find with path halving + union by size
def main():
    f=sorted(os.listdir('/input'))[0]
    d=open('/input/'+f,'rb').read()
    try:
        import json
        a=json.loads(b'['+d.strip().replace(b' ',b',').replace(b'\n',b',')+b']')
    except Exception:
        a=list(map(int,d.split()))
    n=a[0];m=a[1]
    o='/output/'+f[:-2]+'out'
    if n==1:
        open(o,'w').write('0\n');return
    if m<n-1:
        open(o,'w').write('-1\n');return
    u=a[2::3];v=a[3::3];w=a[4::3]
    p=list(range(n));s=[1]*n;t=0;c=0
    for i in sorted(range(m),key=w.__getitem__):
        x=u[i];y=v[i]
        while p[x]!=x:
            p[x]=p[p[x]];x=p[x]
        while p[y]!=y:
            p[y]=p[p[y]];y=p[y]
        if x!=y:
            if s[x]<s[y]:x,y=y,x
            p[y]=x;s[x]+=s[y];t+=w[i];c+=1
            if c==n-1:break
    open(o,'w').write(str(t if c==n-1 else -1)+'\n')
main()

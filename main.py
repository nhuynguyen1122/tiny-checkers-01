import json as J,os,urllib.request as U
R=[i//4 for i in range(32)]
F=[i%4*2+i//4%2 for i in range(32)]
S=[[] for _ in range(32)];P=[[] for _ in range(32)]
for i in range(32):
 for d in range(4):
  a=1 if d<2 else -1;b=-1 if d%2==0 else 1;x,y=R[i]+a,F[i]+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:S[i].append((d,x*4+y//2))
  x,y=R[i]+2*a,F[i]+2*b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:P[i].append((d,(R[i]+a)*4+(F[i]+b)//2,x*4+y//2))
M=[R[i]*9 for i in range(32)]
K=[int(10-(abs(F[i]-3.5)+abs(R[i]-3.5))) for i in range(32)]
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[1][i]=100+M[i];V[2][i]=170+K[i];V[3][i]=-100-M[31-i];V[4][i]=-170-K[31-i]
T={};N=[0];C=[20000];Y=[[0]*32 for _ in range(32)]
class Z(Exception):pass
def T_(m):return ''.join(chr(97+F[x])+str(R[x]+1) for x in m[1])
def X(b,s,q,p,a,c,v,o):
 e=0;w=7 if s==0 else 0
 for d,m,l in P[q]:
  if p==1 and d>1 or p==3 and d<2:continue
  t=b[m]
  if not t or b[l] or s==0 and t<3 or s==1 and t>2:continue
  e=1;y=b[q];b[q]=0;b[m]=0;b[l]=p
  if p&1 and R[l]==w:o.append((v+(100 if t&1 else 170)+40,tuple(a+[l]),tuple(c+[m])))
  else:X(b,s,l,p,a+[l],c+[m],v+(100 if t&1 else 170),o)
  b[q]=y;b[m]=t;b[l]=0
 if not e and c:o.append((v,tuple(a),tuple(c)))
def G(b,s,o=0):
 r=[];w=(1,2) if s==0 else (3,4)
 for q,p in enumerate(b):
  if p in w:X(b,s,q,p,[q],[],0,r)
 if r or o:r.sort(key=lambda m:(-m[0],-Y[m[1][0]][m[1][-1]]));return r
 for q,p in enumerate(b):
  if p not in w:continue
  for d,l in S[q]:
   if p==1 and d>1 or p==3 and d<2:continue
   if not b[l]:r.append((40 if p&1 and R[l]==(7 if s==0 else 0) else R[l] if s==0 else 7-R[l],(q,l),()))
 r.sort(key=lambda m:(-m[0],-Y[m[1][0]][m[1][-1]]));return r
def A(b,m):
 _,a,c=m;p=b[a[0]];b[a[0]]=0;d=-V[p][a[0]]
 for x in c:d-=V[b[x]][x];b[x]=0
 if p==1 and R[a[-1]]==7:p=2
 if p==3 and R[a[-1]]==0:p=4
 b[a[-1]]=p;return d+V[p][a[-1]]
def B(b,s):
 for q,p in enumerate(b):
  if s==0 and p not in (1,2) or s==1 and p not in (3,4):continue
  for d,l in S[q]:
   if p==1 and d>1 or p==3 and d<2:continue
   if not b[l]:return 1
 return 0
def Q(b,s,a,z,q,n,v,y):
 N[0]+=1
 if N[0]>C[0]:raise Z()
 x=v if s==0 else -v
 if x>=z:return z
 if x>a:a=x
 if q<=0 or n>=40:return a
 m=G(b,s,1)
 if not m:return -100000+y if not B(b,s) else a
 for m in m:
  o=b[:];w=A(b,m);y2=-Q(b,1-s,-z,-a,q-1,0,v+w,y+1);b[:]=o
  if y2>=z:return z
  if y2>a:a=y2
 return a
def D(b,s,d,a,z,y,n,v):
 N[0]+=1
 if N[0]>C[0]:raise Z()
 if n>=40:return 0
 k=(bytes(b),s);e=T.get(k);A0=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<z:z=e[1]
  if a>=z:return e[1]
 if d<=0:return Q(b,s,a,z,8,n,v,y)
 m=G(b,s)
 if not m:return -100000+y
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 t=None;u=-10**9;f=2
 for x in m:
  o=b[:];w=A(b,x);r=-D(b,1-s,d-1,-z,-a,y+1,0 if x[2] else n+1,v+w);b[:]=o
  if r>u:u=r;t=x
  if r>a:a=r
  if a>=z:Y[x[1][0]][x[1][-1]]+=d*d;f=1;break
 if f!=1:f=0 if u>A0 else 2
 T[k]=(d,u,f,t)
 return u
def H(b,s,n,m):
 v=sum(V[p][i] for i,p in enumerate(b) if p)
 if len(m)==1:return m[0]
 p=sum(1 for x in b if x);t,C[0]=[(12,50000),(10,35000),(9,25000),(8,18000)][(p>11)+(p>15)+(p>19)]
 N[0]=0;best=m[0]
 for d in range(2,t+1):
  try:
   a=-10**9;bv=-10**9;bm=m[0]
   for x in m:
    o=b[:];e=A(b,x);r=-D(b,1-s,d-1,-10**9,-a,1,0 if x[2] else n+1,v+e);b[:]=o
    if r>bv:bv=r;bm=x
    if r>a:a=r
   best=bm;m.remove(bm);m.insert(0,bm)
  except Z:break
 return best
def W(g):
 f=g["position"].split();b=[".bBwW".index(c) for c in f[0]];s=0 if f[1]=="b" else 1;n=int(f[2]);m=G(b,s);l=g["legal_moves"]
 if {T_(x) for x in m}!={*l}:return l[0]
 return T_(H(b,s,n,m))
def O(a,d):
 q=U.Request(os.environ["MAKEFUN_ENV_URL"]+a,data=J.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q) as r:return J.load(r)
 except Exception:raise SystemExit("env error")
while 1:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=O("/move",{"game":g["game"],"move":W(g)})

import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def P(p,b):
 q=R.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q)as x:return json.load(x)
 except Exception:return{"status":"err"}
S=[-1]*128;J=[-1]*128
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d,(a,c)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+c
  if 0<=x<8 and 0<=y<8:S[i*4+d]=x*4+((y-(x&1))//2)
  x=r+2*a;y=f+2*c
  if 0<=x<8 and 0<=y<8:J[i*4+d]=x*4+((y-(x&1))//2)
PM=[0]*32;PK=[0]*32;MR=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);v=(0,0,2,4,7,11,16,0)[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f%7==0:v-=1
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 PM[i]=v;z=min(f,7-f)+min(r,7-r);PK[i]=3*z-6;a=7-r;MR[i]=a*4+(((7-f)-(a&1))//2)
Z=[(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def Q(t):f=ord(t[0])-97;r=int(t[1])-1;return r*4+((f-(r&1))//2)
def F(s):
 b=w=k=0
 for i,c in enumerate(s.split()[0]):
  if c!='.':
   m=1<<i
   if c in'bB':b|=m
   else:w|=m
   if c.isupper():k|=m
 return b,w,k
def V(b,w,k):
 s=0;m=b|w
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1
  if b>>q&1:s+=100+PM[q] if k>>q&1==0 else 200+PK[q]
  else:s-=100+PM[MR[q]] if k>>q&1==0 else 200+PK[MR[q]]
 return s
def D(a,q,g,s,o,t,u,c):
 f=0
 for d in Z[s*2+g]:
  x=J[q*4+d]
  if x<0 or o>>x&1:continue
  y=S[q*4+d]
  if not t>>y&1:continue
  f=1;z=u|1<<y
  if not g and((s==0 and x>=28)or(s==1 and x<4)):c.append((a,x,z,1,g))
  else:D(a,x,g,s,o&~(1<<y),t&~(1<<y),z,c)
 if not f and u:c.append((a,q,u,0,g))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=[];m=u
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;D(q,q,k>>q&1,s,o&~(1<<q),t,0,c)
 if c:return c
 v=[];m=u
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=k>>q&1
  for d in Z[s*2+g]:
   x=S[q*4+d]
   if x>=0 and not o>>x&1:v.append((q,x,0,1 if(s==0 and x>=28)or(s==1 and x<4)else 0,g))
 return v
def A(b,w,k,s,m):
 f,t,a,r,g=m
 if s==0:b^=1<<f|1<<t;w&=~a
 else:w^=1<<f|1<<t;b&=~a
 k=k&~(1<<f)&~a|((1<<t)if r or g else 0)
 return b,w,k
T={};NN=0;LM=8000
class C(Exception):pass
def H(b,w,k,s,d,a,e):
 global NN
 NN+=1
 if NN>LM:raise C
 z=(b,w,k,s);y=T.get(z)
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1:a=max(a,y[1])
  else:e=min(e,y[1])
  if a>=e:return y[1]
 m=G(b,w,k,s)
 if not m:return-100000-d
 if d<=0 and not m[0][2]:return V(b,w,k)*(1 if s==0 else-1)
 if y:m.sort(key=lambda x:(x!=y[3],-x[2].bit_count(),-x[3]))
 else:m.sort(key=lambda x:(-x[2].bit_count(),-x[3]))
 o=a;u=-1000000;n=m[0]
 for x in m:
  v=-H(*A(b,w,k,s,x),1-s,d-1,-e,-a)
  if v>u:u=v;n=x
  if v>a:a=v
  if a>=e:break
 T[z]=(d,u,0 if o<u<e else 1 if u>=e else 2,n)
 if len(T)>300000:T.clear()
 return u
def W(b,w,k,s,L):
 global LM,NN
 p=[]
 for t in L:
  q=[Q(t[i:i+2])for i in range(0,len(t),2)];a=0
  for x,y in zip(q,q[1:]):
   if abs(x//4-y//4)==2:a|=1<<[S[x*4+d]for d in range(4)if J[x*4+d]==y][0]
  f=q[0];g=k>>f&1;r=1 if(s==0 and q[-1]>=28)or(s==1 and q[-1]<4)else 0
  p.append((t,(f,q[-1],a,r,g)))
 if len(p)==1:return p[0][0]
 n=(b|w).bit_count()
 LM,DM=(25000,7)if n>=18 else(40000,8)if n>=12 else(60000,9)if n>=7 else(100000,12)
 p.sort(key=lambda z:(-z[1][2].bit_count(),-z[1][3]))
 o=p[0][0]
 for d in range(2,DM+1):
  NN=0
  try:
   a=-1000000;u=None
   for t,x in p:
    v=-H(*A(b,w,k,s,x),1-s,d-1,-1000000,-a)
    if v>a:a=v;u=t
   o=u
  except C:break
 return o
def Y(pos,L,s):
 try:
  b,w,k=F(pos);return W(b,w,k,s,L)
 except Exception:
  return L[0]
f=0
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="err":
  f+=1
  if f>5:sys.exit("env down")
  continue
 f=0
 while g.get("status")=="your_move":
  m=Y(g["position"],g["legal_moves"],g["colour"]!="black")
  h=P("/move",{"game":g["game"],"move":m})
  if h.get("status")=="err":
   g=P("/game",{})
   if g.get("status")=="your_move":h=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   else:break
  g=h
 print(g.get("game"),g.get("outcome"),g.get("reason"))
print("done",g.get("wins"),g.get("draws"),g.get("losses"))

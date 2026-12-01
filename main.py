import json as j,os,random as r,urllib.request as u
M=10**5;N=17000
D=(1,1,-1,-1);F=(-1,1,-1,1)
S=[-1]*128;P=[-1]*128;A=[0]*32;K=[0]*32
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1)
 A[q]=6*a+3*(b in(3,4))-2*(b%7==0)
 K[q]=7-abs(a-3)-abs(b-3)
 for d in range(4):
  c=a+D[d];e=b+F[d]
  if 0<=c<8 and 0<=e<8:S[q*4+d]=c*4+(e>>1)
  c+=D[d];e+=F[d]
  if 0<=c<8 and 0<=e<8:P[q*4+d]=c*4+(e>>1)
g=r.Random(9)
Z=[[g.getrandbits(64) for _ in[0]*32] for _ in[0]*4]
Y=g.getrandbits(64)
NN=0;AB=0;LM=0;TT={};KI=[0]*256;UN=[];I=[0]*1024
def W(s,k,q):
 q=31-q if s else q
 v=(200+K[q])if k else(100+A[q])
 return v*(1,-1)[s]
class T:
 __slots__=("o","k","s","q","p","h","c")
 def __init__(t):t.o=[0,0];t.k=t.s=t.q=t.p=t.h=t.c=0
def V(x):
 t=T();a,b,c=x.split()
 for q,ch in enumerate(a):
  if ch==".":continue
  v=1<<q;s=ch in"wW";k=ch<"a"
  t.o[s]|=v;t.k|=v*k
  t.c+=W(s,k,q);t.h^=Z[s*2+k][q]
 t.s=b=="w"
 if t.s:t.h^=Y
 t.q=int(c);return t
def C(t,k,y):return(not k)*((y>=28)if t.s==0 else y<4)
def J(t,f,q,k,o,e,c,a):
 n=0
 for d in(range(4)if k else range(2*t.s,2*t.s+2)):
  l=P[q*4+d]
  if l<0 or(o>>l)&1:continue
  y=S[q*4+d]
  if not(e>>y)&1:continue
  n=1;w=c|(1<<y)
  if C(t,k,l):a.append(f|(l<<5)|(w<<10)|(1<<42))
  else:J(t,f,l,k,o&~(1<<y),e&~(1<<y),w,a)
 if not n and c:a.append(f|(q<<5)|(c<<10))
def G(t):
 s=t.s;v=t.o[s];e=t.o[1-s];o=t.o[0]|t.o[1];a=[];z=[];m=v
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(t.k>>q)&1;J(t,q,q,k,o&~l,e,0,a)
  for d in(range(4)if k else range(2*t.s,2*t.s+2)):
   y=S[q*4+d]
   if y>=0 and not(o>>y)&1:z.append(q|(y<<5)|(C(t,k,y)<<42))
 return list(dict.fromkeys(a)) if a else z
def mk(t,v):
 UN.append((t.o[:],t.k,t.s,t.q,t.h,t.c,t.p))
 f=v&31;y=(v>>5)&31;c=v>>10&0xFFFFFFFF;z=v>>42&1;s=t.s;a=1<<f;b=1<<y;w=(t.k>>f)&1
 t.q=0 if c else t.q+1
 while c:
  l=c&-c;q=l.bit_length()-1;c^=l;d=(t.k>>q)&1
  t.o[1-s]&=~l;t.c-=W(1-s,d,q);t.h^=Z[(1-s)*2+d][q]
  if d:t.k&=~l
 t.c-=W(s,w,f);t.o[s]=(t.o[s]&~a)|b;n=w or z;t.c+=W(s,n,y)
 if w:t.k=(t.k&~a)|b
 elif z:t.k|=b
 t.h^=Z[s*2+w][f]^Z[s*2+n][y]^Y;t.s^=1;t.p+=1
def un(t):t.o,t.k,t.s,t.q,t.h,t.c,t.p=UN.pop()
def E(t):
 return t.c*(1,-1)[t.s]
def O(t,a,m,p):
 def k(v):
  if v==m:return 1<<40
  c=v>>10&0xFFFFFFFF
  if c:return(1<<39)+c.bit_count()*400+200*(v>>42&1)
  if v>>42&1:return 1<<38
  if v in(KI[p*2],KI[p*2+1]):return 1<<37
  return I[v&1023]
 return sorted(a,key=k,reverse=1)
def X(t,d,a,b,p):
 global NN,AB
 NN+=1
 if LM and NN>=LM:AB=1;return 0
 if t.q>=40:return 0
 v=G(t)
 if not v:return-M+p
 if t.p>=400:return 0
 if d<=0 and not(v[0]>>10&0xFFFFFFFF):return E(t)
 k=(t.h,t.q,t.p);e=TT.get(k);m=0
 if e:
  m=e[3]
  if e[0]>=d:
   s=e[1]
   if e[2]==1 or(e[2]==2 and s>=b)or(e[2]==3 and s<=a):return s
 v=O(t,v,m,p);a0=a;B=-M-1;W=v[0]
 for i,n in enumerate(v):
  u=d-1-(i>2 and d>2 and not(n>>10))
  mk(t,n);s=-X(t,u,-b,-a,p+1)if i<1 else-X(t,u,-a-1,-a,p+1)
  if i and a<s:s=-X(t,d-1,-b,-a,p+1)
  un(t)
  if AB:return 0
  if s>B:B=s;W=n
  if s>a:a=s
  if a>=b:
   if not(n>>10&0xFFFFFFFF)and not(n>>42&1):
    if KI[p*2]!=n:KI[p*2+1]=KI[p*2];KI[p*2]=n
    I[n&1023]+=d*d
   break
 f=3 if B<=a0 else(2 if B>=b else 1)
 TT[k]=(d,B,f,W);return B
def R(t,x):
 global NN,AB,LM
 if len(TT)>2e5:TT.clear()
 if len(x)==1:return x[0]
 c=[]
 for s in x:
  q=[(ord(s[i+1])-49)*4+((ord(s[i])-97)>>1) for i in range(0,len(s),2)];w=0
  for a,b in zip(q,q[1:]):
   if abs((b>>2)-(a>>2))==2:w|=1<<((a+b)//2+((a>>2)&1))
  f2=q[0];y=q[-1]
  c.append([s,f2|(y<<5)|(w<<10)|(C(t,t.k>>f2&1,y)<<42),0])
 NN=0;B=c[0]
 for d in range(1,65):
  LM=0 if d==1 else N;AB=0;a=-M-1
  for n in c:
   mk(t,n[1]);n[2]=-X(t,d-1,-M-1,-a,1);un(t)
   if AB:break
   if n[2]>a:a=n[2]
  if AB:break
  c.sort(key=lambda n:n[2],reverse=1);B=c[0]
  if B[2]>=M-100:break
 LM=0;return B[0]
U2=os.environ["MAKEFUN_ENV_URL"]
def H(p,b):
 try:return j.load(u.urlopen(u.Request(U2+p,j.dumps(b).encode())))
 except Exception:raise SystemExit
while True:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=V(g["position"]);t.p=g["plies"]
  g=H("/move",{"game":g["game"],"move":R(t,g["legal_moves"])})

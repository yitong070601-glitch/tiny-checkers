import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
NM=[F[(i&3)*2+(i>>2&1)]+str(i//4+1)for i in range(32)]
ST=[-1]*128;JU=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(q>>2&1)
 for d,(u,v) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a=r+u;b=f+v
  if 0<=a<8 and 0<=b<8:ST[q*4+d]=a*4+(b>>1)
  a+=u;b+=v
  if 0<=a<8 and 0<=b<8:JU[q*4+d]=a*4+(b>>1)
AD=[0,0,2,4,7,11,16,0]
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(q>>2&1)
 v=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if r==0:v+=8 if f in(2,6)else(4 if f==4 else 0)
 MP[q]=v;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
def cr(s,q):return(s==0 and q>=28)or(s==1 and q<4)
def dr(k,s):return range(4)if k else range(2)if s==0 else range(2,4)
def jp(st,q,k,ds,oc,tm,tk,s,C):
 a=0
 for d in ds:
  l=JU[q*4+d]
  if l<0 or oc>>l&1:continue
  m=ST[q*4+d]
  if not tm>>m&1:continue
  a=1;n=tk|1<<m
  if not k and cr(s,l):C.append(st|l<<5|1<<10|n<<11)
  else:jp(st,l,k,ds,oc^1<<m,tm^1<<m,n,s,C)
 if not a and tk:C.append(st|q<<5|tk<<11)
def gen(B,W,K,s):
 us=B if s==0 else W;tm=W if s==0 else B;oc=us|tm;C=[]
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=(K>>q)&1
  jp(q,q,k,dr(k,s),oc^1<<q,tm,0,s,C)
 if C:return C,1
 O=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=(K>>q)&1
  for d in dr(k,s):
   t=ST[q*4+d]
   if t>=0 and not oc>>t&1:O.append(q|t<<5|((0 if k else(1 if cr(s,t)else 0))<<10))
 return O,0
def ap(B,W,K,s,v):
 f=v&31;t=v>>5&31;c=v>>10&1;k=v>>11
 if s==0:B^=1<<f|1<<t;W&=~k
 else:W^=1<<f|1<<t;B&=~k
 K&=~k
 if K>>f&1:K^=1<<f|1<<t
 elif c:K|=1<<t
 return B,W,K
def ev(B,W,K,s):
 a=0;p=0;m=B
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if K>>q&1:a+=130;p+=KP[q]
  else:a+=100;p+=MP[q]
 m=W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if K>>q&1:a-=130;p-=KP[31-q]
  else:a-=100;p-=MP[31-q]
 n=(B|W).bit_count()
 v=a+p+int(a*(24-n)/96)
 return v if s==0 else -v
TT={}
ND=[0]
class CX(Exception):pass
def sr(B,W,K,s,d,a,b,p):
 ND[0]+=1
 if ND[0]>12000:raise CX
 ky=B|W<<32|K<<64|s<<96
 t=TT.get(ky)
 if t and t[0]>=d:
  _,f,v,mv=t
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 mv,cp=gen(B,W,K,s)
 if not mv:return -100000+p
 if d<=0 and not cp:return ev(B,W,K,s)
 mv.sort(key=lambda v:-(v>>11).bit_count())
 if t and t[3] in mv:mv.remove(t[3]);mv.insert(0,t[3])
 bs=-100000;bm=None;ao=a;f=2
 for v in mv:
  B2,W2,K2=ap(B,W,K,s,v)
  x=-sr(B2,W2,K2,s^1,d-1,-b,-a,p+1)
  if x>bs:bs=x;bm=v
  if x>a:a=x
  if a>=b:f=1;break
 if bs<=ao:f=2
 elif bs>=b:f=1
 else:f=0
 TT[ky]=(d,f,bs,bm)
 return bs
def rt(B,W,K,s):
 mv,cp=gen(B,W,K,s)
 if len(mv)==1:return mv[0]
 if len(TT)>300000:TT.clear()
 sc={v:0 for v in mv};bs=mv[0]
 for d in range(1,13):
  ND[0]=0
  try:
   a=-100000;bv=-100000;bm=None
   for v in sorted(mv,key=lambda v:-sc[v]):
    B2,W2,K2=ap(B,W,K,s,v)
    x=-sr(B2,W2,K2,s^1,d-1,-100000,-a,1)
    sc[v]=x
    if x>bv:bv=x;bm=v
    if x>a:a=x
   bs=bm
  except CX:break
 return bs
def fp(B,W,K,s,f,t,tk):
 if not tk:return[f,t]
 oc=(B|W)^1<<f;tm=W if s==0 else B;k=(K>>f)&1
 ds=dr(k,s)
 P=[]
 def rc(q,pa,k2,o2,m2):
  if q==t and k2==tk and len(pa)>1:P.extend(pa);return 1
  for d in ds:
   l=JU[q*4+d]
   if l<0 or o2>>l&1:continue
   m=ST[q*4+d]
   if not m2>>m&1:continue
   n=k2|1<<m
   if not k and cr(s,l):
    if l==t and n==tk:P.extend(pa+[l]);return 1
    continue
   if rc(l,pa+[l],n,o2^1<<m,m2^1<<m):return 1
  return 0
 rc(f,[f],0,oc,tm)
 return P
def post(p,b):
 with urllib.request.urlopen(U+p,json.dumps(b).encode()) as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:
   B=W=K=0;t=g["position"].split()
   for i,ch in enumerate(t[0]):
    if ch=='b':B|=1<<i
    elif ch=='B':B|=1<<i;K|=1<<i
    elif ch=='w':W|=1<<i
    elif ch=='W':W|=1<<i;K|=1<<i
   s=t[1]=='w'
   v=rt(B,W,K,s)
   m="".join(NM[q] for q in fp(B,W,K,s,v&31,v>>5&31,v>>11))
  except Exception:
   m=g["legal_moves"][0]
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":m})
  except Exception:g=post("/game",{})

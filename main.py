import json,os,sys,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
F='abcdefgh'
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[-1]*128;J=[-1]*128;M=[-1]*1024
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4&1)
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y-(x&1))//2;S[q*4+d]=t
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:
    l=x*4+(y-(x&1))//2;J[q*4+d]=l;M[q*32+l]=t
V=[0,0,2,4,7,11,16,0]
P=[0]*32;K=[0]*32
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4&1)
 v=V[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 P[q]=v
 c=min(f,7-f)+min(r,7-r);K[q]=3*c-6
def C(b,q,p,ds,pa,out):
 f=0
 for d in ds:
  m=S[q*4+d];l=J[q*4+d]
  if m>=0 and l>=0 and b[m]*p<0 and b[l]==0:
   f=1;e=b[m];b[m]=0;b[q]=0;b[l]=p
   if p==1 and l>=28 or p==-1 and l<4:out.append(pa+[l])
   else:C(b,l,p,ds,pa+[l],out)
   b[m]=e;b[q]=p;b[l]=0
 if not f and len(pa)>1:out.append(pa)
def G(b,sd):
 cp=[]
 for q,p in enumerate(b):
  if p*sd>0:C(b,q,p,(0,1,2,3) if abs(p)==2 else (0,1) if p>0 else (2,3),[q],cp)
 if cp:return cp
 qu=[]
 for q,p in enumerate(b):
  if p*sd>0:
   for d in (0,1,2,3) if abs(p)==2 else (0,1) if p>0 else (2,3):
    t=S[q*4+d]
    if t>=0 and b[t]==0:qu.append([q,t])
 return qu
def E(b,sd):
 m=0;p=0;n=0
 for q,v in enumerate(b):
  if v:
   n+=1
   if v>0:m+=100 if v==1 else 175;p+=P[q] if v==1 else K[q]
   else:m-=100 if v==-1 else 175;p-=P[31-q] if v==-1 else K[31-q]
 s=m+p+m*(24-n)//96
 return s if sd>0 else -s
def Y(b,m):
 p=b[m[0]];b[m[0]]=0
 for i in range(1,len(m)):
  a=m[i-1];c=m[i]
  if abs(c//4-a//4)==2:b[M[a*32+c]]=0
 if p==1 and m[-1]>=28 or p==-1 and m[-1]<4:p*=2
 b[m[-1]]=p
W=100000
T={}
N=0
B=20000
class X(Exception):pass
def R(b,sd,d,a,be,pl):
 global N
 N+=1
 if N>B:raise X
 if pl>=128:return E(b,sd)
 mv=G(b,sd)
 if not mv:return -W+pl
 cp=abs(mv[0][1]//4-mv[0][0]//4)==2
 if d<=0 and not cp:return E(b,sd)
 k=(tuple(b),sd)
 e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 def _k(m):
  p=b[m[0]]
  cr=50 if (p==1 and m[-1]>=28) or (p==-1 and m[-1]<4) else 0
  if abs(m[1]//4-m[0]//4)==2:
   v=0
   for i in range(1,len(m)):
    a=m[i-1];c=m[i]
    if abs(c//4-a//4)==2:v+=175 if abs(b[M[a*32+c]])==2 else 100
   return 1000+v+cr
  return cr
 mv.sort(key=_k,reverse=True)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 bs=-W;bm=None;a0=a
 for m in mv:
  nb=b[:];Y(nb,m)
  v=-R(nb,-sd,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:break
 T[k]=(d,2 if bs<=a0 else 1 if bs>=be else 0,bs,bm)
 return bs
def H(b,sd,pa):
 global N,T
 if len(pa)==1:return pa[0]
 N=0;T={}
 o=pa[:];bs=o[0]
 for d in range(1,30):
  try:
   sc=[]
   for m in o:
    nb=b[:];Y(nb,m)
    sc.append((-R(nb,-sd,d-1,-W,W,1),m))
   sc.sort(key=lambda x:-x[0])
   o=[m for v,m in sc];bs=o[0]
  except X:break
 return bs
def O(p,bo):
 r=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(r) as x:return json.load(x)
def Q(n):
 f=ord(n[0])-97;r=int(n[1])-1
 return r*4+(f-(r&1))//2
def L(q):
 r=q//4;f=(q%4)*2+(r&1)
 return F[f]+str(r+1)
while True:
 g=O('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  z=g['position'].split()
  b=[0]*32
  for i,ch in enumerate(z[0]):
   b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
  sd=1 if z[1]=='b' else -1
  pa=[[Q(g['legal_moves'][j][i:i+2]) for i in range(0,len(g['legal_moves'][j]),2)] for j in range(len(g['legal_moves']))]
  mv=''.join(L(q) for q in H(b,sd,pa))
  g=O('/move',{'game':g['game'],'move':mv})

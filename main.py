import json as J,os,sys
from urllib.request import*
U=os.getenv("MAKEFUN_ENV_URL")or sys.exit("x")
F="abcdefgh";D=((-1,-1),(-1,1),(1,-1),(1,1));LIM=15000;INF=10**9
def P(p,b):
 try:
  q=Request(U+p,data=J.dumps(b).encode(),headers={"content-type":"application/json"})
  with urlopen(q) as x:return J.load(x)
 except Exception:return{"_e":1}
def fr(i):return (i%4)*2+(i//4)%2,i//4
def at(f,r):return r*4+(f>>1)if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else-1
NB=[];JM=[];MID=[-1]*1024;V=[[0]*32 for _ in range(5)]
for i in range(32):
 f,r=fr(i);n=[];j=[];c=2 if 2<=f<=5 and 2<=r<=5 else 0
 V[1][i]=100+r*6+(5 if r==0 else 0)+c;V[3][i]=100+(7-r)*6+(5 if r==7 else 0)+c;V[2][i]=V[4][i]=300+(3 if c else 0)
 for df,dr in D:
  n.append(at(f+df,r+dr));l=at(f+2*df,r+2*dr)
  if l>=0:m=at(f+df,r+dr);j.append((m,l,dr));MID[i*32+l]=m
 NB.append(n);JM.append(j)
def C(b,s,i,p,o):
 pc=b[i];f,r=fr(i);k=pc%2==0;t=1 if s==0 else-1
 for m,l,dr in JM[i]:
  if b[l] or not b[m]:continue
  q=b[m]
  if (q-1)//2==s or(not k and dr!=t):continue
  b[i]=0;b[m]=0;b[l]=pc
  if(s==0 and r+2*dr==7)or(s==1 and r+2*dr==0):b[l]=pc+1;o.append(p+(l,))
  else:
   n=len(o);C(b,s,l,p+(l,),o)
   if len(o)==n:o.append(p+(l,))
  b[i]=pc;b[m]=q;b[l]=0
def Gc(b,s):
 o=[]
 for i in range(32):
  if b[i] and(b[i]-1)//2==s:C(b,s,i,(i,),o)
 return o
def G(b,s):
 o=Gc(b,s)
 if o:return o
 for i in range(32):
  pc=b[i]
  if not pc or(pc-1)//2!=s:continue
  k=pc%2==0;t=1 if s==0 else-1
  for d in range(4):
   j=NB[i][d]
   if j<0 or b[j]:continue
   if not k and D[d][1]!=t:continue
   o.append((i,j))
 return o
def A(b,m):
 pc=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  x=MID[a*32+c]
  if x>=0:b[x]=0
 f,r=fr(m[-1])
 if pc==1 and r==7:pc=2
 elif pc==3 and r==0:pc=4
 b[m[-1]]=pc
def E(b,s):
 t=0
 for i,pc in enumerate(b):
  if pc:t+=V[pc][i] if(pc-1)//2==s else-V[pc][i]
 return t
TT={};KL={};ND=[0]
def O(ms,b,s,d,tt):
 kl=KL.get(d,())
 def K(m):
  v=-100000 if m==tt else-1000 if m in kl else 0;c=0
  for a,cc in zip(m,m[1:]):
   x=MID[a*32+cc]
   if x>=0:c+=100 if b[x]%2 else 300
  return v-c*10
 ms.sort(key=K)
def Q(b,s,al,be):
 ND[0]+=1
 ms=Gc(b,s)
 if not ms:
  qm=G(b,s)
  if not qm:return-100000
  ms=[m for m in qm if b[m[0]]%2 and((s==0 and fr(m[-1])[1]==7)or(s==1 and fr(m[-1])[1]==0))]
 st=E(b,s)
 if st>=be:return be
 if st>al:al=st
 if not ms:return al
 O(ms,b,s,0,None)
 for m in ms:
  n=b[:];A(n,m);sc=-Q(n,1-s,-be,-al)
  if sc>=be:return be
  if sc>al:al=sc
 return al
def S(b,s,d,al,be,pl):
 ND[0]+=1
 if ND[0]>LIM:return E(b,s)
 if d<=0:return Q(b,s,al,be)
 k=(tuple(b),s,d);e=TT.get(k);tt=None
 if e:
  fl,v,tt=e
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=al:return v
 ms=G(b,s)
 if not ms:return-100000+pl
 O(ms,b,s,pl,tt);best=-INF;bv=None;a0=al
 for j,m in enumerate(ms):
  n=b[:];A(n,m)
  if j==0:sc=-S(n,1-s,d-1,-be,-al,pl+1)
  else:
   sc=-S(n,1-s,d-1,-al-1,-al,pl+1)
   if al<sc<be:sc=-S(n,1-s,d-1,-be,-al,pl+1)
  if sc>best:best=sc;bv=m
  if sc>al:al=sc
  if al>=be:break
 TT[k]=(1 if best>=be else 2 if best<=a0 else 0,best,bv)
 if best>=be and bv:
  kl=KL.setdefault(pl,[None,None])
  if bv!=kl[0]:kl[1]=kl[0];kl[0]=bv
 return best
def H(b,s):
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;bm=ms[0]
 for d in range(1,13):
  if ND[0]>=LIM:break
  if bm in ms:ms.remove(bm);ms.insert(0,bm)
  cur=None;ba=-INF;al=-INF
  for m in ms:
   n=b[:];A(n,m);sc=-S(n,1-s,d-1,-INF,-al,1)
   if sc>ba:ba=sc;cur=m
   if sc>al:al=sc
  if cur and ND[0]<=LIM:bm=cur
  if ND[0]>LIM:break
 return bm
def Y(pos,legal):
 f0,sd,_=pos.split();b=[0]*32
 for i,ch in enumerate(f0):b[i]=".bBwW".index(ch)
 s=0 if sd=="b" else 1
 if not G(b,s):return legal[0]
 mv=H(b,s);st="".join(F[fr(i)[0]]+str(fr(i)[1]+1)for i in mv)
 return st if st in legal else legal[0]
while True:
 g=P("/game",{})
 if g.get("status")=="done" or"_e"in g:break
 while g.get("status")=="your_move":
  mv=Y(g["position"],g["legal_moves"]);g=P("/move",{"game":g["game"],"move":mv})
  if"_e"in g:g=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})

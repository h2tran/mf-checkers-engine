import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=tuple(i//4 for i in range(32))
F=tuple((i%4)*2+i//4%2 for i in range(32))
S=[];J=[]
for s in range(32):
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  for A,n in((S,1),(J,2)):
   r,f=R[s]+n*dr,F[s]+n*df
   A.append(r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else -1)
KP=tuple(4*(min(F[s],7-F[s])+min(R[s],7-R[s]))-8 for s in range(32))
MP=(3,5,5,3,1,1,1,-1,1,6,6,1,6,9,9,4,8,13,13,8,15,18,18,13,20,22,22,20,0,0,0,0)
KV=250;MATE=10**5;LIM=15000
TT={};HIS=[0]*2048;NOD=[0]
class Ab(Exception): pass
def pk(f,t,c,cr): return f|t<<5|c<<10|cr<<42
def jp(s,fr,O,T,tk,kg,ms,sd):
 a=0
 for d in range(4):
  if kg or d//2==sd:
   m=S[s*4+d]
   if m<0 or not T>>m&1: continue
   l=J[s*4+d]
   if l<0 or O>>l&1: continue
   a=1;t=tk|1<<m
   if not kg and((sd==0 and l>=28)or(sd==1 and l<4)): ms.append(pk(fr,l,t,1))
   else: jp(l,fr,O&~(1<<m),T&~(1<<m),t,kg,ms,sd)
 if not a and tk: ms.append(pk(fr,s,tk,0))
def gen(B,W,K,sd):
 U2=B if sd==0 else W;T=W if sd==0 else B;O=B|W;ms=[]
 u=U2
 while u:
  l=u&-u;s=l.bit_length()-1;u^=l
  jp(s,s,O&~l,T,0,K>>s&1,ms,sd)
 if ms: return ms,1
 u=U2
 while u:
  l=u&-u;s=l.bit_length()-1;u^=l
  kg=K>>s&1
  for d in range(4):
   if kg or d//2==sd:
    t=S[s*4+d]
    if t>=0 and not O>>t&1: ms.append(pk(s,t,0,1 if not kg and((sd==0 and t>=28)or(sd==1 and t<4))else 0))
 return ms,0
def ap(B,W,K,sd,m):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if sd==0: B^=1<<f|1<<t;W&=~c
 else: W^=1<<f|1<<t;B&=~c
 K&=~c
 if K>>f&1: K^=1<<f|1<<t
 elif m>>42: K|=1<<t
 return B,W,K
def ev(B,W,K,sd):
 mt=0;ps=0
 for X,sn in((B,1),(W,-1)):
  x=X
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l;t=s if sn>0 else 31-s
   if K>>s&1: mt+=sn*KV;ps+=sn*KP[t]
   else: mt+=sn*100;ps+=sn*MP[t]
 n=B.bit_count()+W.bit_count()
 v=mt+ps+mt*(24-n)//96
 return v if sd==0 else -v
def sr(B,W,K,sd,q,d,a,b,p):
 NOD[0]+=1
 if NOD[0]>LIM: raise Ab
 if q>=40: return 0
 k=(B,W,K,sd,q);e=TT.get(k);tm=0
 if e:
  tm=e[3]
  if e[0]>=d:
   s=e[2];s=s-p if s>MATE-1000 else s+p if s<-MATE+1000 else s
   if e[1]==0: return s
   if e[1]==1 and s>=b: return s
   if e[1]==2 and s<=a: return s
 ms,cp=gen(B,W,K,sd)
 if not ms: return -MATE+p
 if d<=0 and not cp: return ev(B,W,K,sd)
 ms.sort(key=lambda m:(-(m==tm),-((c:=m>>10&0xFFFFFFFF).bit_count()*100+((c&K).bit_count()*150)+(m>>42)*300)-HIS[sd*1024+(m&31)*32+(m>>5&31)]))
 bs=-MATE-1;bm=ms[0];ao=a
 for m in ms:
  v=-sr(*ap(B,W,K,sd,m),1-sd,0 if m>>10 else q+1,d-1 if d>0 else 0,-b,-a,p+1)
  if v>bs: bs=v;bm=m
  if bs>a: a=bs
  if a>=b:
   if not m>>10: HIS[sd*1024+(m&31)*32+(m>>5&31)]+=d*d
   break
 fl=2 if bs<=ao else 1 if bs>=b else 0
 TT[k]=(d,fl,bs+p if bs>MATE-1000 else bs-p if bs<-MATE+1000 else bs,bm)
 return bs
def choose(B,W,K,sd,q,ms):
 if len(ms)==1: return ms[0]
 NOD[0]=0;bm=ms[0]
 for d in range(1,13):
  try:
   cur={}
   for m in ms:
    cur[m]=-sr(*ap(B,W,K,sd,m),1-sd,0 if m>>10 else q+1,d-1,-MATE,MATE,1)
   bm=max(cur,key=cur.get)
  except Ab: break
 return bm
def ix2(f,r): return r*4+(f-r%2)//2
def ix(a): return ix2(ord(a[0])-97,int(a[1])-1)
def mt(m,lg):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 for s in lg:
  p=[ix(s[i:i+2]) for i in range(0,len(s),2)]
  if p[0]!=f or p[-1]!=t: continue
  cc=0
  for a,b in zip(p,p[1:]):
   if abs(R[b]-R[a])==2: cc|=1<<ix2((F[a]+F[b])//2,(R[a]+R[b])//2)
  if cc==c: return s
 return lg[0]
def parse(p):
 a,b,c=p.split();B=W=K=0
 for i,ch in enumerate(a):
  if ch!='.':
   z=1<<i
   if ch in 'bB': B|=z
   else: W|=z
   if ch.isupper(): K|=z
 return B,W,K,b=='w',int(c)
def post(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as x: return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  B,W,K,sd,q=parse(g["position"])
  ms,cp=gen(B,W,K,sd)
  g=post("/move",{"game":g["game"],"move":mt(choose(B,W,K,sd,q,ms),g["legal_moves"])})
 print(g['game'],g['outcome'],g['reason'])
print('done',g.get('wins'),g.get('draws'),g.get('losses'))

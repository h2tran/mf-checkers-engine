import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):return json.load(u.urlopen(u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})))
D=((1,1),(1,-1),(-1,1),(-1,-1));R=[(i//4,(i%4)*2+i//4%2)for i in range(32)];DS=((0,1),(2,3))
def nb(i,a,b):
 r,f=R[i];x,y=r+a,f+b;return x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1
S=[[nb(i,a,b)for a,b in D]for i in range(32)]
PS=(3,5,5,3,1,1,1,-1,1,6,6,1,6,9,9,4,8,13,13,8,15,18,18,13,20,22,22,20,0,0,0,0)
TT={};HI=[0]*2048;ND=[0]
class A(Exception):pass
def cp(B,W,K,sd,s,c,fr,out):
 kg=(K>>s)&1;f=0
 for d in range(4)if kg else DS[sd]:
  m=S[s][d];t=S[m][d]if m>=0 else-1
  if t<0:continue
  if sd==0:
   if not(W>>m)&1 or((B|W)>>t)&1:continue
   B2=B^(1<<s)|(1<<t);W2=W^(1<<m);K2=(K&~(1<<s))&~(1<<m)
  else:
   if not(B>>m)&1 or((B|W)>>t)&1:continue
   W2=W^(1<<s)|(1<<t);B2=B^(1<<m);K2=(K&~(1<<s))&~(1<<m)
  if kg:K2|=1<<t
  f=1
  if(sd==0 and t>=28)or(sd==1 and t<4):out.append((fr,t,c|(1<<m),1))
  else:cp(B2,W2,K2,sd,t,c|(1<<m),fr,out)
 if not f and c:out.append((fr,s,c,0))
def gen(B,W,K,sd):
 o=B if sd==0 else W;out=[]
 for s in range(32):
  if(o>>s)&1:cp(B,W,K,sd,s,0,s,out)
 if out:return out
 for s in range(32):
  if(o>>s)&1:
   for d in range(4)if(K>>s)&1 else DS[sd]:
    t=S[s][d]
    if t>=0 and not((B|W)>>t)&1:out.append((s,t,0,1 if(sd==0 and t>=28)or(sd==1 and t<4)else 0))
 return out
def ap(B,W,K,sd,m):
 fr,to,c,cr=m;kg=(K>>fr)&1
 if sd==0:B=B^(1<<fr)|(1<<to);W&=~c
 else:W=W^(1<<fr)|(1<<to);B&=~c
 K=K&~(1<<fr)&~c
 if kg or cr:K|=1<<to
 return B,W,K
def ev(B,W,K,sd):
 m=0;p=0;n=0
 for s in range(32):
  z=4*(min(R[s][1],7-R[s][1])+min(R[s][0],7-R[s][0]))-8
  if(B>>s)&1:
   n+=1
   if(K>>s)&1:m+=250;p+=z
   else:m+=100;p+=PS[s]
  elif(W>>s)&1:
   n+=1
   if(K>>s)&1:m-=250;p-=z
   else:m-=100;p-=PS[31-s]
 v=m+p+m*(24-n)//96
 return v if sd==0 else -v
def od(v,K,sd,bm):
 def k(m):
  fr,to,c,cr=m;x=HI[sd*1024+fr*32+to]
  if cr:x+=300
  while c:
   l=c&-c;s=l.bit_length()-1;c^=l;x+=250 if(K>>s)&1 else 100
  if m==bm:x+=100000
  return x
 v.sort(key=k,reverse=True)
def sr(B,W,K,sd,q,d,al,be,pl):
 ND[0]+=1
 if ND[0]>15000:raise A
 if q>=40:return 0
 ky=(B,W,K,sd,q);e=TT.get(ky);bm=e[3]if e else None
 if e and e[0]>=d:
  _,fl,sc,_=e
  if sc>99000:sc-=pl
  elif sc<-99000:sc+=pl
  if fl==0:return sc
  if fl==1 and sc>al:al=sc
  if fl==2 and sc<be:be=sc
  if al>=be:return sc
 mv=gen(B,W,K,sd)
 if not mv:return -(100000-pl)
 if d<=0 and not mv[0][2]:return ev(B,W,K,sd)
 od(mv,K,sd,bm);a0=al;bs=-1e9;bt=None
 for m in mv:
  B2,W2,K2=ap(B,W,K,sd,m)
  sc=-sr(B2,W2,K2,1-sd,0 if m[2]else q+1,d-1,-be,-al,pl+1)
  if sc>bs:bs=sc;bt=m
  if sc>al:al=sc
  if al>=be:
   if not m[2]:HI[sd*1024+m[0]*32+m[1]]+=d*d
   break
 fl=0
 if bs<=a0:fl=2
 elif bs>=be:fl=1
 TT[ky]=(d,fl,bs+(pl if bs>99000 else -pl if bs<-99000 else 0),bt)
 return bs
def ch(B,W,K,sd,q):
 mv=gen(B,W,K,sd)
 if len(mv)==1:return mv[0]
 if len(TT)>3e5:TT.clear()
 ND[0]=0;best=mv[0]
 for d in range(1,13):
  try:
   od(mv,K,sd,best)
   bs=-1e9;bm=None;al=-1e9
   for m in mv:
    B2,W2,K2=ap(B,W,K,sd,m)
    sc=-sr(B2,W2,K2,1-sd,0 if m[2]else q+1,d-1,-1e9,-al,1)
    if sc>bs:bs=sc;bm=m
    if sc>al:al=sc
   best=bm
  except A:break
 return best
def ix(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+(f-r%2)//2
def mt(mv,lg):
 fr,to,c,cr=mv
 for s in lg:
  q=[ix(s[i:i+2])for i in range(0,len(s),2)]
  if q[0]!=fr or q[-1]!=to:continue
  cc=0
  for a,b in zip(q,q[1:]):
   ra,fa=R[a];rb,fb=R[b]
   if abs(ra-rb)==2:cc|=1<<S[a][(0 if rb>ra else 2)+(0 if fb>fa else 1)]
  if cc==c:return s
 return lg[0]
while 1:
 g=P('/game',{})
 if g['status']=='done':print('done',g['wins'],g['draws'],g['losses']);break
 if g['status']!='your_move':continue
 p=g['position'].split();bd=p[0];sd=0 if p[1]=='b' else 1;q=int(p[2]);B=W=K=0
 for i,a in enumerate(bd):
  if a=='b':B|=1<<i
  elif a=='B':B|=1<<i;K|=1<<i
  elif a=='w':W|=1<<i
  elif a=='W':W|=1<<i;K|=1<<i
 s=mt(ch(B,W,K,sd,q),g['legal_moves'])
 r=P('/move',{'game':g['game'],'move':s})
 print(g['game'],r['status'],r.get('result'),flush=True)

import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
Q=lambda r,f:r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
ST=[[-1]*4 for _ in range(32)];JM=[[(-1,-1)]*4 for _ in range(32)];PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;PM[s]=r*2+(2 if 2<=f<=5 else 0)+(4 if r==0 else 0);PK[s]=8-(abs(2*f-7)+abs(2*r-7))//2
 for i,(dr,df) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  m=Q(r+dr,f+df);ST[s][i]=m;JM[s][i]=(Q(r+2*dr,f+2*df) if m>=0 else -1,m)
def gen(bm,bk,wm,wk,t,co=0):
 B=(bm,bk,wm,wk);mm,kk=(wm,wk) if t else (bm,bk);oc=bm|bk|wm|wk;o=[]
 def R(B,s):
  a,b,c,d=B
  return (a,b,c&~(1<<s),d&~(1<<s)) if t else (a&~(1<<s),b&~(1<<s),c,d)
 def P(B,s,kg,pth,tk):
  a,b,c,d=B
  if t:
   if kg:d|=1<<s
   else:c|=1<<s
  elif kg:b|=1<<s
  else:a|=1<<s
  return (a,b,c,d,pth,len(tk))
 def J(B,s,kg,pth,tk):
  a,b,c,d=B;en=(c|d) if t==0 else (a|b);oc2=a|b|c|d;ds=(0,1,2,3) if kg else ((0,1) if t==0 else (2,3));got=0
  for q in ds:
   l,md=JM[s][q]
   if l>=0 and (en>>md)&1 and not (oc2>>l)&1:
    got=1;nb=(a,b,c&~(1<<md),d&~(1<<md)) if t==0 else (a&~(1<<md),b&~(1<<md),c,d)
    if not kg and l//4==(0 if t else 7):o.append(P(nb,l,1,pth+(l,),tk+(md,)))
    else:J(nb,l,kg,pth+(l,),tk+(md,))
  if not got and len(pth)>1:o.append(P(B,s,kg,pth,tk))
 x=mm|kk
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;J(R(B,s),s,(kk>>s)&1,(s,),())
 if o:return o
 if co:return o
 x=mm|kk
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;kg=(kk>>s)&1
  for q in ((0,1,2,3) if kg else ((0,1) if t==0 else (2,3))):
   uu=ST[s][q]
   if uu>=0 and not (oc>>uu)&1:
    o.append(P(R(B,s),uu,1 if not kg and uu//4==(0 if t else 7) else kg,(s,uu),()))
 return o
def ev(bm,bk,wm,wk):
 s=0;n=0
 for x,g,tb in ((bm,1,PM),(wm,-1,PM),(bk,1,PK),(wk,-1,PK)):
  while x:
   b=x&-x;i=b.bit_length()-1;x^=b;s+=g*((100 if tb is PM else 130)+tb[i if g>0 else 31-i]);n+=1
 if n<24:s+=s*(24-n)//48
 return s
TT={};H=[[0]*32 for _ in range(32)];K=[0]*64;N=0;LIM=20000
class NL(Exception):pass
def sr(bm,bk,wm,wk,t,d,a,b,p,nc):
 global N;N+=1
 if N>LIM:raise NL
 if nc>=40:return 0
 k=(bm,bk,wm,wk,t,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:return qs(bm,bk,wm,wk,t,a,b,p)
 ms=gen(bm,bk,wm,wk,t)
 if not ms:return -99990+p
 ms.sort(key=lambda m:(-(m[4]==e[3]) if e else 0,-m[5],-(K[p]==(m[4][0],m[4][-1])),-H[m[4][0]][m[4][-1]]))
 bv=-99999;bmv=ms[0];ao=a
 for m in ms:
  v=-sr(m[0],m[1],m[2],m[3],1-t,d-1,-b,-a,p+1,0 if m[5] else nc+1)
  if v>bv:bv=v;bmv=m
  if v>a:a=v
  if a>=b:
   if not m[5]:H[m[4][0]][m[4][-1]]+=d*d;K[p]=m[4]
   break
 fl=2 if bv<=ao else 1 if bv>=b else 0
 if len(TT)>300000:TT.clear()
 TT[k]=(d,fl,bv,bmv[4]);return bv
def qs(bm,bk,wm,wk,t,a,b,p):
 global N;N+=1
 if N>LIM:raise NL
 st=ev(bm,bk,wm,wk)
 if t:st=-st
 if st>=b:return b
 if st>a:a=st
 ms=gen(bm,bk,wm,wk,t,1)
 if not ms:return st
 ms.sort(key=lambda m:-m[5])
 for m in ms:
  v=-qs(m[0],m[1],m[2],m[3],1-t,-b,-a,p+1)
  if v>a:a=v
  if a>=b:break
 return a
def think(bm,bk,wm,wk,t,nc):
 global N;ms=gen(bm,bk,wm,wk,t)
 if len(ms)==1:return ms[0]
 N=0;best=ms[0];d=1
 while d<40:
  try:
   ms.sort(key=lambda m:(-m[5],-H[m[4][0]][m[4][-1]]));ms.insert(0,ms.pop(ms.index(best)));a=-99999
   for m in ms:
    v=-sr(m[0],m[1],m[2],m[3],1-t,d-1,-100000,-a,1,0 if m[5] else nc+1)
    if v>a:a=v;best=m
   d+=1
  except NL:break
 return best
def parse(p):
 f=p.split();z=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  if ch!='.':z['bBwW'.index(ch)]|=1<<i
 return *z,0 if f[1]=='b' else 1,int(f[2])
def nm(s):
 r=s//4;return F[(s%4)*2+r%2]+str(r+1)
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception:sys.exit(p)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,t,nc=parse(g["position"]);m=think(bm,bk,wm,wk,t,nc)
  g=post("/move",{"game":g["game"],"move":"".join(nm(s) for s in m[4])})

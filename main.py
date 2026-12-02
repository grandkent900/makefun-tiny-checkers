import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
A=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;a=[];j=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  x,y=f+df,r+dr;a.append(y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1)
  x,y=f+2*df,r+2*dr;j.append(y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1)
 A.append(a);J.append(j)
def jp(b,i,p,pa,ca,o):
 x=0
 for d in range(4):
  if p==1 and d>1 or p==-1 and d<2:continue
  a=A[i][d];l=J[i][d]
  if a>=0 and l>=0 and b[a]*p<0 and not b[l]:
   q=b[a];b[a]=0;b[i]=0;b[l]=p;x=1
   if p==1 and l//4==7 or p==-1 and l//4==0:o.append((pa+(l,),ca+(a,)))
   else:jp(b,l,p,pa+(l,),ca+(a,),o)
   b[a]=q;b[i]=p;b[l]=0
 if not x and len(pa)>1:o.append((pa,ca))
def gn(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,(i,),(),o)
 if o:return sorted(o,key=lambda m:-len(m[1]))
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if p==1 and d>1 or p==-1 and d<2:continue
    a=A[i][d]
    if a>=0 and not b[a]:o.append(((i,a),()))
 return sorted(o,key=lambda m:0 if (b[m[0][0]]==1 and m[0][1]//4==7 or b[m[0][0]]==-1 and m[0][1]//4==0) else 1)
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  r=i//4
  if p==1:t+=100+5*r+(8 if r==0 else 0)
  elif p==-1:t-=100+5*(7-r)+(8 if r==7 else 0)
  elif p==2:t+=300
  elif p==-2:t-=300
 return t*s
T={};N=[0];L=15000
class X(Exception):pass
def sr(b,s,d,a,be):
 N[0]+=1
 if N[0]>L:raise X
 m=gn(b,s)
 if not m:return -10000-d
 if d<=0:
  if m[0][1]:
   if d<-10:return ev(b,s)
  else:return ev(b,s)
 k=(tuple(b),s,d);e=T.get(k)
 if e:
  v,f=e
  if f==0 or f==1 and v>=be or f==2 and v<=a:return v
 bs=-99999;ao=a
 for pa,ca in m:
  p=b[pa[0]];sv=[b[c] for c in ca];b[pa[0]]=0
  for c in ca:b[c]=0
  z=pa[-1];b[z]=2 if p==1 and z//4==7 else -2 if p==-1 and z//4==0 else p
  v=-sr(b,-s,d-1,-be,-a)
  b[z]=0;b[pa[0]]=p
  for c,w in zip(ca,sv):b[c]=w
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:T[k]=(bs,1);return bs
 T[k]=(bs,0 if bs>ao else 2)
 return bs
def ch(pos,legal):
 q=pos.split();b=[0]*32
 for i,c in enumerate(q[0]):b[i]=1 if c=='b' else 2 if c=='B' else -1 if c=='w' else -2 if c=='W' else 0
 s=1 if q[1]=='b' else -1
 if len(legal)==1:return legal[0]
 if len(T)>60000:T.clear()
 bm=None;N[0]=0
 for d in range(2,9):
  try:
   ms=gn(b,s)
   if bm:ms.sort(key=lambda m:m[0]!=bm)
   bv=-99999;bb=None
   for pa,ca in ms:
    p=b[pa[0]];sv=[b[c] for c in ca];b[pa[0]]=0
    for c in ca:b[c]=0
    z=pa[-1];b[z]=2 if p==1 and z//4==7 else -2 if p==-1 and z//4==0 else p
    v=-sr(b,-s,d-1,-99999,99999)
    b[z]=0;b[pa[0]]=p
    for c,w in zip(ca,sv):b[c]=w
    if v>bv:bv=v;bb=pa
   bm=bb
  except X:break
 if bm is None:return legal[0]
 r=''.join(F[(i%4)*2+i//4%2]+str(i//4+1) for i in bm)
 return r if r in legal else legal[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=ch(g["position"],g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":m})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)

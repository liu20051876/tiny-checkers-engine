import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
Q=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;w=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b;w.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 and y%2==x%2 else -1)
 N.append(w)
T={};C=[0];B=25000
class A(Exception):pass
def O(s):return 'w' if s=='b' else 'b'
def J(b,s,g,p,t,o):
 q=b[s];n=0
 for k in D(q,g):
  m=N[s][k]
  if m<0:continue
  v=b[m]
  if v=='.' or v.lower()==g:continue
  l=N[m][k]
  if l<0 or b[l]!='.':continue
  n=1;b[s]='.';b[m]='.';b[l]=q
  if q.islower() and l//4==(7 if g=='b' else 0):o.append((p+(l,),t+((m,v),)))
  else:J(b,l,g,p+(l,),t+((m,v),),o)
  b[s]=q;b[m]=v;b[l]='.'
 if not n and t:o.append((p,t))
def M(b,g):
 o=[]
 for s in range(32):
  if b[s]!='.' and b[s].lower()==g:J(b,s,g,(s,),(),o)
 if o:return o
 for s in range(32):
  if b[s]!='.' and b[s].lower()==g:
   q=b[s]
   for k in D(q,g):
    l=N[s][k]
    if l>=0 and b[l]=='.':o.append(((s,l),()))
 return o
def D(q,g):return (0,1,2,3) if q.isupper() else ((0,1) if g=='b' else (2,3))
def V(b,g):
 B=0;W=0;n=0;oB=0;oW=0
 for i,p in enumerate(b):
  if p=='.':continue
  n+=1;r=i//4;f=(i%4)*2+r%2;o=0
  for k in D(p,p.lower()):
   l=N[i][k]
   if l>=0 and b[l]=='.':o+=1
  if p.isupper():v=130+(2 if 2<=f<=5 else 0)
  else:v=100+(3*r+3*(r==0) if p=='b' else 21-3*r+3*(r==7))+(2 if 2<=f<=5 else 0)
  if p.lower()=='b':B+=v;oB+=o
  else:W+=v;oW+=o
 d=B-W;s=d+2*(oB-oW)+d*(24-n)//120
 return s if g=='b' else -s
def P(b,m):
 p,t=m;q=b[p[0]]
 for i,_ in t:b[i]='.'
 b[p[0]]='.';z=p[-1]
 b[z]=q.upper() if q.islower() and z//4==(7 if q=='b' else 0) else q
 return q
def W(b,m,q):
 p,t=m;b[p[-1]]='.';b[p[0]]=q
 for i,v in t:b[i]=v
def X(b,g,a,z,q):
 C[0]+=1
 if C[0]>B:raise A
 s=V(b,g)
 if s>=z:return z
 if s>a:a=s
 if q>12:return a
 m=M(b,g)
 if not m:return -10000
 c=[x for x in m if x[1]]
 if not c:return a
 for x in c:
  y=P(b,x);v=-X(b,O(g),-z,-a,q+1);W(b,x,y)
  if v>a:a=v
  if a>=z:return z
 return a
def S(b,g,d,a,z):
 C[0]+=1
 if C[0]>B:raise A
 k=''.join(b)+g;h=T.get(k)
 if h and h[0]>=d:
  if h[2]==0:return h[1]
  if h[2]==1 and h[1]>=z:return h[1]
  if h[2]==2 and h[1]<=a:return h[1]
 m=M(b,g)
 if not m:return -10000-d
 if d==0:
  c=[x for x in m if x[1]]
  if not c:return V(b,g)
  return X(b,g,a,z,0)
 a0=a;w=-10**9;f=2;y=None;m.sort(key=lambda x:-len(x[1]))
 if h and h[3] in m:m.remove(h[3]);m.insert(0,h[3])
 for x in m:
  q=P(b,x);v=-S(b,O(g),d-1,-z,-a);W(b,x,q)
  if v>w:w=v;y=x
  if v>a:a=v
  if a>=z:f=1;break
 else:f=0 if w>a0 else 2
 T[k]=(d,w,f,y)
 return w
def H(b,g,L):
 m=M(b,g)
 n=[''.join(Q[i] for i in p) for p,_ in m]
 if set(n)!=set(L):
  print("MISMATCH",g,''.join(b),file=sys.stderr)
  m=[x for x in m if ''.join(Q[i] for i in x[0]) in L]
  if not m:return L[0]
 if len(m)==1:return ''.join(Q[i] for i in m[0][0])
 C[0]=0;T.clear();best=m[0]
 for d in range(1,10):
  try:
   a=-10**9;bb=None;o=sorted(m,key=lambda x:-len(x[1]))
   if best in o:o.remove(best);o.insert(0,best)
   for x in o:
    q=P(b,x);v=-S(b,O(g),d-1,-10**9,-a);W(b,x,q)
    if v>a:a=v;bb=x
   if bb:best=bb
  except A:break
 return ''.join(Q[i] for i in best[0])
def R(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as x:return {"_e":x.code}
if __name__=="__main__":
 while True:
  g=R("/game",{})
  if g.get("status")=="done":break
  if "_e" in g:sys.exit("game err")
  while g.get("status")=="your_move":
   L=g["legal_moves"];b=list(g["position"].split()[0]);s=g["position"].split()[1]
   h=R("/move",{"game":g["game"],"move":H(b,s,L)})
   if "_e" in h:
    h=R("/move",{"game":g["game"],"move":L[0]})
    if "_e" in h:
     h=R("/resign",{"game":g["game"]});break
   g=h
  print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)

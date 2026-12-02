import sys,os,json,urllib.request
def I(r,c):return 0<=r<8 and 0<=c<8
def J(b,r,c,s):
 p=b[r*8+c];R=[]
 for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1)):
  r1,c1,r2,c2=r+dr,c+dc,r+2*dr,c+2*dc
  if I(r2,c2):
   q=b[r1*8+c1]
   if q and(q<3)!=(s<3)and not b[r2*8+c2]:
    n=b[:];n[r*8+c]=0;n[r1*8+c1]=0;v=p
    if p==1 and r2==7:v=2
    if p==3 and r2==0:v=4
    n[r2*8+c2]=v
    if v!=p:R.append([(r2,c2)])
    else:
     t=J(n,r2,c2,s)
     R+=[[(r2,c2)]+x for x in t]if t else[[(r2,c2)]]
 return R
def G(b,s):
 C=[];Q=[]
 for r in range(8):
  for c in range(8):
   p=b[r*8+c]
   if not p or(s==1)!=(p<3):continue
   for j in J(b,r,c,s):C.append([(r,c)]+j)
   f=1 if s==1 else-1
   D=[(f,-1),(f,1)]if p in(1,3)else[(-1,-1),(-1,1),(1,-1),(1,1)]
   for dr,dc in D:
    r1,c1=r+dr,c+dc
    if I(r1,c1)and not b[r1*8+c1]:Q.append([(r,c),(r1,c1)])
 return C or Q
def A(b,m):
 n=b[:];r0,c0=m[0];p=n[r0*8+c0];n[r0*8+c0]=0
 for i in range(1,len(m)):
  r1,c1=m[i];pr,pc=m[i-1]
  if abs(r1-pr)==2:n[((pr+r1)//2)*8+((pc+c1)//2)]=0
  if i>1:n[pr*8+pc]=0
  v=p
  if p==1 and r1==7:v=2
  if p==3 and r1==0:v=4
  n[r1*8+c1]=v;p=v
 return n
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if not p:continue
  r,c=i//8,i%8;k=3-abs(c-3.5)
  if p==1:v=100+r*6+2*k
  elif p==3:v=100+(7-r)*6+2*k
  else:v=300+3*k
  t+=v if p<3 else-v
 return t if s==1 else-t
def S(b,s,d,a,be):
 ms=G(b,s)
 if not ms:return-10000-d
 if d==0:return E(b,s)
 ms.sort(key=lambda m:-len(m))
 for m in ms:
  v=-S(A(b,m),3 if s==1 else 1,d-1,-be,-a)
  if v>a:a=v
  if a>=be:break
 return a
def best(b,s,d=7):
 ms=G(b,s)
 if not ms:return None
 ms.sort(key=lambda m:-len(m))
 bv=-10**9;bm=ms[0];a=-10**9
 for m in ms:
  v=-S(A(b,m),3 if s==1 else 1,d-1,-10**9,-a)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
 return bm
def sq(r,c):return chr(97+c)+str(8-r)
def fmt(m):return''.join(sq(r,c)for r,c in m)
def start():
 b=[0]*64
 for r in range(3):
  for c in range(8):
   if(r+c)%2==1:b[r*8+c]=1
 for r in range(5,8):
  for c in range(8):
   if(r+c)%2==1:b[r*8+c]=3
 return b
def main():
 u=os.environ.get('MAKEFUN_ENV_URL','')
 b=start();s=1
 while u:
  try:
   with urllib.request.urlopen(u,timeout=9)as r:st=json.loads(r.read().decode())
  except Exception as e:print('read fail',e,file=sys.stderr);return
  if isinstance(st,dict):
   if isinstance(st.get('board'),list)and len(st['board'])==64:b=[int(x)for x in st['board']]
   for k in('side','to_move'):
    if k in st:s=1 if str(st[k]).lower().startswith('b')else 3
   if st.get('game_over')or st.get('status')in('over','done','finished'):return
  m=best(b,s)
  if not m:return
  try:
   q=urllib.request.Request(u,data=json.dumps({'move':fmt(m)}).encode(),headers={'Content-Type':'application/json'},method='POST')
   with urllib.request.urlopen(q,timeout=9)as r:st=json.loads(r.read().decode())
   if isinstance(st,dict)and isinstance(st.get('board'),list)and len(st['board'])==64:b=[int(x)for x in st['board']]
   else:b=A(b,m)
  except Exception as e:print('post fail',e,file=sys.stderr);return
if __name__=='__main__':main()

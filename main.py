import json,os,urllib.request as R
E=os.environ["MAKEFUN_ENV_URL"]
P=lambda p,b:json.load(R.urlopen(E+p,json.dumps(b).encode()))
ix=lambda s:4*(ord(s[1])-49)+(ord(s[0])-97)//2
NB=[[(d>1,r+dr<<2|(f+df)>>1,r+2*dr<<2|(f+2*df)>>1 if 0<=r+2*dr<8>f+2*df>=0 else -1)for d,(dr,df)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1)))if 0<=r+dr<8>f+df>=0]for i in range(32)for r,f in((i>>2,(i&3)<<1|i>>2&1),)]
A=(8,4,6,10,14,19,32,0)
def pa(s):
 bs,ts,nc=s.split();b=w=k=0
 for i,c in enumerate(bs):
  t=1<<i
  if c in"bB":b|=t
  elif c in"wW":w|=t
  if c in"BW":k|=t
 return b,w,k,ts=="w",int(nc)
L=0xe0e0e0e;l=L<<4;R0=L>>1;r=R0<<4
C=lambda o,e:((o>>3&L|o>>4&l)&e>>7)|((o>>4&R0|o>>5&r)&e>>9)
G=lambda o,e:((o<<5&L|o<<4&l)&e<<9)|((o<<4&R0|o<<3&r)&e<<7)
def gen(b,w,k,m,q):
 me,op=(w,b)if m else(b,w);oc=b|w;e=0xffffffff^oc;cs=[];ss=[]
 def dfs(src,c,cm,ik):
  fd=0
  for kd,md,dt in NB[c]:
   if dt>=0 and(ik or kd==m)and op>>md&1 and not cm>>md&1 and(not oc>>dt&1 or dt==src):
    fd=1;nm=cm|1<<md
    if not ik and(dt<4 if m else dt>27):cs.append((src,dt,nm))
    else:dfs(src,dt,nm,ik)
  if not fd and cm:cs.append((src,c,cm))
 p=me&(G(op,e)|C(op,e)&k if m else C(op,e)|G(op,e)&k)
 while p:
  s=(p&-p).bit_length()-1;p&=p-1;dfs(s,s,0,k>>s&1)
 if cs:return cs,1
 if q:return (B(me)|F(me&k)if m else F(me)|B(me&k))&e,0
 p=me
 while p:
  s=(p&-p).bit_length()-1;p&=p-1;ik=k>>s&1
  for kd,dt,_ in NB[s]:
   if(ik or kd==m)and not oc>>dt&1:ss.append((s,dt,0))
 return ss,0
def do(b,w,k,m,mv):
 s,d,cm=mv;sb,db=1<<s,1<<d;ik=k>>s&1;nk=(k^sb if ik else k)&~cm
 if ik or(d<4 if m else d>27):nk|=db
 return(b&~cm,(w^sb)|db,nk,0)if m else((b^sb)|db,w&~cm,nk,1)
F=lambda x:x<<4|(x&0x0e0e0e0e)<<3|(x&0x70707070)<<5
B=lambda x:x>>4|(x&0x70707070)>>3|(x&0x0e0e0e0e)>>5
D=lambda i:abs(4*(i&3)+2*(i>>2&1)-7)
a=[100+A[i>>2]+7-D(i)for i in range(32)]
u=[148-abs(2*(i>>2)-7)-D(i)for i in range(32)]
def lut(a):
 t=[0]
 for v in a:t+=[v+x for x in t]
 return t
X,Y,KT=[(lut(s[:16]),lut(s[16:]))for s in(a,a[::-1],u)]
v=lambda p,t:t[0][p&65535]+t[1][p>>16]
def ev(b,w,k,m):
 bk,wk=b&k,w&k;sc=v(b^bk,X)-v(w^wk,Y)+v(bk,KT)-v(wk,KT)
 oc=b|w;e=0xffffffff^oc
 sc+=((F(b)&e).bit_count()-(B(w)&e).bit_count())*3
 sc+=((B(bk)&e).bit_count()-(F(wk)&e).bit_count())*4
 tot=oc.bit_count()
 if tot>9:sc+=((b&6).bit_count()-(w>>29&3).bit_count())*9
 sc+=sc*(24-tot)//112
 return-sc if m else sc
class Z(Exception):pass
TT={};BUD=36000;INF=99999
sg=lambda v:(v>39999)-(v<-39999)
def ch(ps,lm,cap):
 if len(lm)==1:return lm[0]
 b,w,k,m,nc=pa(ps)
 len(TT)>99999 and TT.clear();nd=0
 def key(b,w,k,m,n,p):return b,w,k,m+2*(n+40*min(46,cap-p))
 def ab(xb,xw,xk,xm,dp,al,bt,pl,ncp):
  nonlocal nd
  if ncp>39:return 0
  nd+=1
  if nd>=BUD:raise Z()
  ky=key(xb,xw,xk,xm,ncp,pl);te=TT.get(ky);tm=te[3]if te else None
  if te and te[0]>=dp:
   v=te[2];v-=pl*sg(v)
   if not te[1] or v>=bt and te[1]>0 or v<=al and te[1]<0:return v
  ms,ic=gen(xb,xw,xk,xm,not dp)
  if not ms:return pl-50000
  if pl>=cap:return 0
  if not(dp or ic):return ev(xb,xw,xk,xm)*min(24,40-ncp)//24
  ms.sort(key=lambda x:(x!=tm,-x[2].bit_count()))
  oa=al;bv=-INF;bs=None;nnc=0 if ic else ncp+1;d=max(0,dp-1)
  for ix,mv in enumerate(ms):
   nb,nw,nk,nm=do(xb,xw,xk,xm,mv)
   if ix and dp:
    rd=ix>2 and dp>3 and not ic and al+1==bt
    v=-ab(nb,nw,nk,nm,d-rd,-al-1,-al,pl+1,nnc)
    if rd and v>al:v=-ab(nb,nw,nk,nm,d,-al-1,-al,pl+1,nnc)
    if al<v<bt:v=-ab(nb,nw,nk,nm,d,-bt,-al,pl+1,nnc)
   else:v=-ab(nb,nw,nk,nm,d,-bt,-al,pl+1,nnc)
   if v>bv:bv=v;bs=mv
   if v>al:
    al=v
    if al>=bt:break
  if dp:TT[ky]=(dp,(bv>=bt)-(bv<=oa),bv+pl*sg(bv),bs)
  return bv
 rk=key(b,w,k,m,nc,0);best=0
 for dp in range(1,24):
  try:
   v=ab(b,w,k,m,dp,-INF,INF,0,nc);best=TT[rk][3]
   if v>39999:break
  except Z:break
 for x in lm:
  s=a=ix(x[:2]);c=0
  for i in range(2,len(x),2):
   d=ix(x[i:i+2])
   if abs(d-a)>5:c|=1<<((a+d)//2+(a>>2&1))
   a=d
  if(s,a,c)==best:return x
 return lm[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["max_plies"]-g["plies"])})

import json,os
from http.client import HTTPConnection as H
S=[[-1]*4 for _ in range(32)];J=[x[:]for x in S]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[q][d]=x*4+(y>>1);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
B=[1<<v for v in range(32)]
E=((0,1,2,3),(0,1),(2,3))
NM=[chr(97+(j*2+(r&1)))+str(r+1) for r in range(8) for j in range(4)]
PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=r*(r+1)//2 if r<7 else 0
 v+=3*(2<=r<=5 and 2<=f<=5);v-=f in(0,7);v+=[0,0,8,0,4,0,8,0][f] if r==0 else 0
 PM[q]=v;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
Q=[PM[31-q] for q in range(32)];W=[PK[31-q] for q in range(32)]
N=[0];T={};K=[0]*512;Y=[0]*2048
class X(Exception):pass
def j(f,q,g,s,o,t,c,p,a):
 y=False
 for d in E[0 if g else s+1]:
  l=J[q][d]
  if l<0 or o&B[l]:continue
  m=S[q][d]
  if not t&B[m]:continue
  y=True;n=c|B[m]
  if not g and (l>>2)+7*s==7:a.append((f,l,n,1,p+[l]))
  else:p.append(l);j(f,l,g,s,o^B[m],t^B[m],n,p,a);p.pop()
 if not y and c:a.append((f,q,c,0,tuple(p)))
def G(b,w,k,s):
 u=b if s==0 else w;v=w if s==0 else b;o=b|w;a=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;j(q,q,k>>q&1,s,o^x,v,0,[q],a)
 if a:return a
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=k>>q&1
  for d in E[0 if g else s+1]:
   t=S[q][d]
   if t>=0 and not o&B[t]:a.append((q,t,0,1 if not g and (t>>2)+7*s==7 else 0,(q,t)))
 return a
def V(b,w,k,s):
 a=0;p=0
 for m,pm,pk,g in((b,PM,PK,1),(w,Q,W,-1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x
   if k&x:a+=g*200;p+=g*pk[q]
   else:a+=g*100;p+=g*pm[q]
 n=(b|w).bit_count();v=a+p+a*(24-n)//96
 return v if s==0 else -v
def M(b,w,k,s,v):
 f,t,c,w2,_=v;x=B[f];y=B[t]
 if s==0:b=(b^x)|y;w&=~c
 else:w=(w^x)|y;b&=~c
 k&=~c
 if w2:k|=y
 elif k&x:k=(k^x)|y
 return b,w,k
def O(v,k,s,z,p):
 a=[]
 for mv in v:
  t=0
  if mv==z:t+=1000000
  c=mv[2]
  if c:t+=(c.bit_count()+(c&k).bit_count())*1600
  if mv[3]:t+=2000
  if mv==K[p*2] or mv==K[p*2+1]:t+=1000
  t+=Y[s*1024+mv[0]*32+mv[1]]//16
  a.append((-t,mv))
 a.sort();return [mv for _,mv in a]
def C(b,w,k,s,d,a,e,p,q):
 N[0]+=1
 if N[0]>8000:raise X()
 if q>=40:return 0
 v=G(b,w,k,s)
 if not v:return -100000+p
 if d<=0 and not v[0][2]:return V(b,w,k,s)
 y=b|(w<<32)|(k<<64)|(s<<96)|(q<<97);n=T.get(y);z=0
 if n:
  t,u,f,m=n;z=m
  if u>=d:
   r=t
   if r>99000:r-=p
   elif r<-99000:r+=p
   if f==0:return r
   if f==1 and r>=e:return r
   if f==2 and r<=a:return r
 o=O(v,k,s,z,p);r=-10**9;m=o[0];h=a;F=True
 for i,mv in enumerate(o):
  nb,nw,nk=M(b,w,k,s,mv);g=0 if mv[2] else q+1
  if F:t=-C(nb,nw,nk,1-s,d-1,-e,-h,p+1,g);F=False
  elif i>2 and not mv[2] and d>2:
   t=-C(nb,nw,nk,1-s,d-2,-h-1,-h,p+1,g)
   if t>h:
    t=-C(nb,nw,nk,1-s,d-1,-h-1,-h,p+1,g)
    if h<t<e:t=-C(nb,nw,nk,1-s,d-1,-e,-h,p+1,g)
  else:
   t=-C(nb,nw,nk,1-s,d-1,-h-1,-h,p+1,g)
   if h<t<e:t=-C(nb,nw,nk,1-s,d-1,-e,-h,p+1,g)
  if t>r:r=t;m=mv
  if t>h:
   h=t
   if h>=e:
    if not mv[2]:
     if K[p*2]!=mv:K[p*2+1]=K[p*2];K[p*2]=mv
     Y[s*1024+mv[0]*32+mv[1]]+=d*d+1
    break
 t=r
 if r>99000:t=r+p
 elif r<-99000:t=r-p
 T[y]=(t,d,2 if r<=a else 1 if r>=e else 0,m)
 if len(T)>3e5:T.clear()
 return r
def R(b,w,k,s,q):
 v=G(b,w,k,s);m=v[0];d=1
 if len(v)>1:
  while d<=24:
   N[0]=0
   try:
    o=O(v,k,s,0,0);z=None;y=h=-10**9
    for mv in o:
     nb,nw,nk=M(b,w,k,s,mv);g=0 if mv[2] else q+1
     t=-C(nb,nw,nk,1-s,d-1,-10**9,-h,1,g)
     if t>y:y=t;z=mv
     if t>h:h=t
    m=z
    if abs(y)>99000:break
    d+=1
   except X:break
 return ''.join(NM[x] for x in m[4])
def P(o):
 t=o.split();s=t[0];b=w=k=0
 for i,ch in enumerate(s):
  if ch!='.':
   b|=B[i]*(ch in 'bB');w|=B[i]*(ch in 'wW');k|=B[i]*ch.isupper()
 return b,w,k,0 if t[1]=='b' else 1,int(t[2])
c=H(os.environ["MAKEFUN_ENV_URL"].split("://",1)[1])
def D(p,y):
 c.request("POST",p,json.dumps(y))
 return json.loads(c.getresponse().read())
while True:
 g=D("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=P(g["position"])
  g=D("/move",{"game":g["game"],"move":R(b,w,k,s,q)})

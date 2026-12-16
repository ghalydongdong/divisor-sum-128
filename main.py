import sys,os,glob
from math import gcd,isqrt
def _sv(l=1000):
 b=bytearray(b"\1")*(l+1);b[:2]=b"\0\0"
 for i in range(2,isqrt(l)+1):
  if b[i]:b[i*i:l+1:i]=b"\0"*((l-i*i)//i+1)
 return[i for i in range(l+1)if b[i]]
S=_sv();B=(2,325,9375,28178,450775,9780504,1795265022);C={}
def prime(n):
 for p in S:
  if p*p>n:return True
  if n%p==0:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 if n%2==0:return 2
 y=2;c=1
 while True:
  g=r=q=1;x=ys=y
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g!=n:return g
  c+=1;y+=1;q=1
def fac(n,o):
 if n==1:return
 if n in C:o.extend(C[n]);return
 if prime(n):C[n]=(n,);o.append(n);return
 d=rho(n);i=len(o);fac(d,o);fac(n//d,o);C[n]=tuple(o[i:])
D={}
def sigma(n):
 if n<1:return 0
 if n in D:return D[n]
 m=n;o=[]
 for p in S:
  if p*p>n:break
  while n%p==0:o.append(p);n//=p
 if n>1:fac(n,o)
 o.sort();r=1;i=0
 while i<len(o):
  j=i
  while j<len(o)and o[j]==o[i]:j+=1
  r*=(o[i]**(j-i+1)-1)//(o[i]-1);i=j
 D[m]=r;return r
def solve(t):
 a=[int(x)for x in t.split()];return"\n".join(str(sigma(n))for n in a)+("\n"if a else"")
def main():
 f=sorted(glob.glob("/input/*.in"))
 if not f:sys.stdout.write(solve(sys.stdin.read()));return
 os.makedirs("/output",exist_ok=True)
 for p in f:
  with open(p)as h:d=solve(h.read())
  with open("/output/"+os.path.basename(p)[:-3]+".out","w")as h:h.write(d)
if __name__=="__main__":main()

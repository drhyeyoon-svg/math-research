// For every t in [1,T]: factor A=2t^2-1, B=2t^2+1 by sieving, then test
// P(n): for all d | n=AB, d + n/d is a perfect square.  Reports every t with P(n),
// flags those where A or B is composite, and counts "near misses".
// Only squarefree n are tested (a term n > 3 of A235334 is squarefree by the known
// reduction), so the near-miss counts refer to squarefree n only.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;

static u64 mulmod(u64 a, u64 b, u64 m){ return (u128)a*b % m; }
static u64 powmod(u64 a, u64 e, u64 m){ u64 r=1; a%=m; while(e){ if(e&1) r=mulmod(r,a,m); a=mulmod(a,a,m); e>>=1;} return r; }
// sqrt of a mod odd prime p, assumes a is QR
static u64 sqrtmod(u64 a, u64 p){
  a%=p; if(a==0) return 0;
  if(p%4==3) return powmod(a,(p+1)/4,p);
  u64 q=p-1, s=0; while(!(q&1)){q>>=1;s++;}
  u64 z=2; while(powmod(z,(p-1)/2,p)!=p-1) z++;
  u64 M=s, c=powmod(z,q,p), t=powmod(a,q,p), R=powmod(a,(q+1)/2,p);
  while(t!=1){ u64 i=0, tt=t; while(tt!=1){ tt=mulmod(tt,tt,p); i++; }
    u64 b=c; for(u64 j=0;j<M-i-1;j++) b=mulmod(b,b,p);
    M=i; c=mulmod(b,b,p); t=mulmod(t,c,p); R=mulmod(R,b,p); }
  return R;
}
static int issq(u128 x){
  long double r = sqrtl((long double)x); u128 s=(u128)r;
  while(s*s>x) s--; while((s+1)*(s+1)<=x) s++;
  return s*s==x;
}
#define MAXF 12
typedef struct { uint32_t p[MAXF]; unsigned char k, sqf, ovf; } fac_t;

int main(int argc,char**argv){
  long T = argc>1? atol(argv[1]) : 1000000;
  u64 *ra = malloc((T+1)*sizeof(u64)), *rb = malloc((T+1)*sizeof(u64));
  fac_t *fa = calloc(T+1,sizeof(fac_t)), *fb = calloc(T+1,sizeof(fac_t));
  for(long t=1;t<=T;t++){ ra[t]=2*(u64)t*t-1; rb[t]=2*(u64)t*t+1; fa[t].sqf=fb[t].sqf=1; }
  u64 P = (u64)sqrtl(2.0L*T*T+1)+2;
  char *comp = calloc(P+1,1);
  for(u64 i=2;i*i<=P;i++) if(!comp[i]) for(u64 j=i*i;j<=P;j+=i) comp[j]=1;
  for(u64 p=3;p<=P;p++){ if(comp[p]) continue;
    u64 inv2 = (p+1)/2;
    for(int sgn=0;sgn<2;sgn++){
      // 2t^2 = 1 (A) or -1 (B)  =>  t^2 = inv2 or -inv2
      u64 a = sgn==0 ? inv2 : p-inv2;
      if(powmod(a,(p-1)/2,p)!=1) continue;
      u64 r = sqrtmod(a,p); u64 roots[2]={r,(p-r)%p}; int nr = (roots[0]==roots[1])?1:2;
      u64 *res = sgn==0? ra: rb; fac_t *ff = sgn==0? fa: fb;
      for(int k=0;k<nr;k++){ u64 t0=roots[k]; if(t0==0) t0=p;
        for(u64 t=t0;t<=(u64)T;t+=p){
          if(res[t]%p) continue; // root but value==p already removed? (safety)
          res[t]/=p; int e=1; while(res[t]%p==0){res[t]/=p;e++;}
          if(e>1) ff[t].sqf=0;
          if(ff[t].k<MAXF-1) ff[t].p[ff[t].k++]=p; else ff[t].ovf=1;
        }
      }
    }
  }
  long hits=0, comphits=0, nearA=0;
  long cnt_primepass_comp=0, single=0, multi=0;
  for(long t=1;t<=T;t++){
    fac_t A=fa[t], B=fb[t];
    if(A.ovf||B.ovf){ fprintf(stderr,"factor table overflow at t=%ld; raise MAXF\n",t); return 2; }
    u64 Ap[MAXF+1], Bp[MAXF+1]; int Ak=A.k, Bk=B.k;
    for(int i=0;i<Ak;i++) Ap[i]=A.p[i]; for(int i=0;i<Bk;i++) Bp[i]=B.p[i];
    if(ra[t]>1) Ap[Ak++]=ra[t];
    if(rb[t]>1) Bp[Bk++]=rb[t];
    u64 Av=2*(u64)t*t-1, Bv=Av+2;
    if(!A.sqf||!B.sqf) continue;
    u64 pr[2*MAXF]; int k=0;
    for(int i=0;i<Ak;i++) pr[k++]=Ap[i];
    for(int i=0;i<Bk;i++) pr[k++]=Bp[i];
    u128 n=(u128)Av*Bv;
    if(k>2){ int found=0; u64 dd=0;
      for(unsigned m=1;m<(1u<<k)-1;m++){ u128 d=1; for(int i=0;i<k;i++) if(m>>i&1) d*=pr[i];
        if(d>n/d) continue; if(d==Av) continue;  // d>n/d, not d*d>n: d*d can exceed 128 bits
        if(issq(d+n/d)){ found++; dd=(u64)d; } }
      if(found){ single++; printf("PAIR t=%ld k=%d pairs=%d e.g. d=%llu\n",t,k,found,(unsigned long long)dd); if(found>=2) multi++; }
    }
    // prime divisors first (cheap filter)
    int ok=1; for(int i=0;i<k&&ok;i++){ if(!issq((u128)pr[i]+n/pr[i])) ok=0; }
    if(!ok) continue;
    if(Ak>1||Bk>1) { cnt_primepass_comp++;
      printf("NEAR t=%ld A=%llu(%d primes) B=%llu(%d primes): all prime d pass\n",t,(unsigned long long)Av,Ak,(unsigned long long)Bv,Bk); }
    for(unsigned m=0;m<(1u<<k)&&ok;m++){ u128 d=1; for(int i=0;i<k;i++) if(m>>i&1) d*=pr[i];
      if(!issq(d+n/d)) ok=0; }
    if(!ok) continue;
    hits++;
    int composite = (Ak>1||Bk>1);
    if(composite){ comphits++; printf("COUNTEREXAMPLE t=%ld\n",t); }
    else if(hits<=40) printf("P(n) t=%ld A=%llu B=%llu (t mod 3=%ld)\n",t,(unsigned long long)Av,(unsigned long long)Bv,t%3);
  }
  printf("t with >=1 nontrivial square pair: %ld, with >=2: %ld\n",single,multi); printf("T=%ld  t with P(n): %ld  with A or B composite: %ld  composite passing all prime d: %ld\n",T,hits,comphits,cnt_primepass_comp);
  return 0;
}

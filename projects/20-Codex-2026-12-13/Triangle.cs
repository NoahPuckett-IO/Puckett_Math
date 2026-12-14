using System;
using System.Numerics;
using System.Linq;
using System.Collections.Generic;

// Exhaust all invariant-factor decompositions. Coordinates are mixed-radix.
public class Triangle {
    int n,k,lower;
    int[] basis,rad,neg,path;
    int[,] sum;
    UInt128[] ban,perm;
    UInt128[,] clash;
    UInt128 full;
    long count,hits;
    public Action<string> Output=Console.WriteLine;
    HashSet<string> classes=new HashSet<string>();
    static UInt128 B(int j)=>(UInt128)1<<j;
    static int Pop(UInt128 u)=>(int)UInt128.PopCount(u);
    static int Low(UInt128 u)=>(int)UInt128.TrailingZeroCount(u);
    static int Gcd(int a,int b)=>b==0?a:Gcd(b,a%b);
    int Digit(int x,int i)=>x/basis[i]%rad[i];
    int Change(int x,int i,int y)=>x+basis[i]*(y%rad[i]-Digit(x,i));
    // Orbit under invertible rescalings and elementary shears, possibly
    // smaller than the full automorphism orbit. Smaller orbits are safe.
    UInt128 Orbit(int x) {
        UInt128 seen=B(x),todo=seen;
        while(todo!=0){
            int a=Low(todo);todo&=todo-1;
            UInt128 more=0;
            for(int i=0;i<rad.Length;i++){
                int r=rad[i];
                for(int t=1;t<r;t++)if(Gcd(t,r)==1)
                    more|=B(Change(a,i,t*Digit(a,i)));
                for(int j=0;j<rad.Length;j++)if(i!=j)
                    more|=B(Change(a,i,Digit(a,i)+Digit(a,j)*(r/Gcd(r,rad[j]))));
            }
            todo|=more&~seen;seen|=more;
        }
        return seen;
    }
    UInt128 Translate(UInt128 x,int v) {
        int a=v<<12;
        return perm[a+(byte)x]|perm[a+256+(byte)(x>>8)]|
               perm[a+512+(byte)(x>>16)]|perm[a+768+(byte)(x>>24)]|
               perm[a+1024+(byte)(x>>32)]|perm[a+1280+(byte)(x>>40)]|
               perm[a+1536+(byte)(x>>48)]|perm[a+1792+(byte)(x>>56)]|
               perm[a+2048+(byte)(x>>64)]|
               perm[a+2304+(byte)(x>>72)]|
               perm[a+2560+(byte)(x>>80)]|
               perm[a+2816+(byte)(x>>88)]|
               perm[a+3072+(byte)(x>>96)]|
               perm[a+3328+(byte)(x>>104)]|
               perm[a+3584+(byte)(x>>112)]|
               perm[a+3840+(byte)(x>>120)];
    }
    bool Extends(UInt128 p,int r,UInt128 blocked){
        while(Pop(p)>=r){
            if(r==1)return true;
            int v=Low(p);p&=p-1;
            if(Extends(p&~Translate(blocked,v),r-1,blocked))return true;
        }
        return false;
    }
    bool Search(int d,UInt128 pool,UInt128 blocked,UInt128 adds){
        if(d>=lower) {
            count++;
            if(!Extends(full&~blocked,k-1,blocked)){
                Output($"FOUND t={k} n={n} group={string.Join("x",rad)}: "+string.Join(",",Enumerable.Range(1,n-1).Where(x=>(B(x)&blocked)!=0)));
                return true;
            }
        }
        if(d>=k-1)return false;
        while(pool!=0 && d+Pop(pool)>=lower){
            int x=Low(pool);
            UInt128 pair=B(x)|B(neg[x]);
            pool&=~pair;
            int e=d+Pop(pair);
            if(e>=k || (adds&pair)!=0 || ((ban[x]|ban[neg[x]])&blocked&~(UInt128)1)!=0)continue;
            UInt128 sums=adds|Translate(blocked-1,x)|Translate(blocked-1,neg[x])|B(sum[x,x])|B(sum[neg[x],neg[x]]);
            if(Search(e,pool&~sums,blocked|pair,sums))return true;
        }
        return false;
    }
    // In order 64 a successful graph for t=13 must be connected.
    // Normalize a basis of its projection onto the elementary direct factor.
    bool Seed(int j,int rank,int yMin,int d,UInt128 blocked,UInt128 adds,UInt128 pool){
        if(j==rank)return Search(d,pool&~blocked&~adds,blocked,adds);
        for(int y=yMin;y<(n>>rank);y++){
            int x=(y<<rank)|(1<<j);
            UInt128 pair=B(x)|B(neg[x]);
            if((pair&adds)!=0 || ((ban[x]|ban[neg[x]])&blocked&~(UInt128)1)!=0)continue;
            int e=d+Pop(pair);
            if(e>=k)continue;
            UInt128 more=adds|Translate(blocked-1,x)|Translate(blocked-1,neg[x])|B(sum[x,x])|B(sum[neg[x],neg[x]]);
            if(Seed(j+1,rank,y,e,blocked|pair,more,pool))return true;
        }
        return false;
    }
    void Test(int[] factors){
        rad=factors;basis=new int[rad.Length];int m=1;count=hits=0;classes.Clear();
        for(int i=0;i<rad.Length;i++){basis[i]=m;m*=rad[i];}
        if(m!=n || n>128)throw new Exception();
        full=UInt128.MaxValue>>(128-n);
        sum=new int[n,n];neg=new int[n];path=new int[k];
        clash=new UInt128[n,n];ban=new UInt128[n];perm=new UInt128[4096*n];
        for(int x=0;x<n;x++)for(int y=0;y<n;y++){
            for(int i=0;i<rad.Length;i++)sum[x,y]+=basis[i]*((Digit(x,i)+Digit(y,i))%rad[i]);
            if(sum[x,y]==0)neg[x]=y;
        }
        UInt128 pool=0;
        for(int x=0;x<n;x++){
            if(x!=0 && sum[x,x]!=neg[x])pool|=B(x);
            ban[x]=B(x)|B(neg[x])|B(sum[x,x]);
            for(int y=0;y<n;y++){
                if(sum[y,y]==x)ban[x]|=B(y);
                clash[x,y]=B(sum[x,y])|B(sum[x,neg[y]])|B(sum[y,neg[x]]);
                for(int mask=1;mask<256;mask++)if((mask&B32(y%8))!=0)
                    perm[(x<<12)+(y/8)*256+mask]|=B(sum[x,y]);
            }
        }
        int rank=rad.TakeWhile(r=>r==2).Count();
        if(n==64 && k==13 && rank>=2){
            if(Seed(0,rank,0,0,1,0,pool))hits++;
            return;
        }
        var orbits=new List<UInt128>();
        for(UInt128 p=pool;p!=0;){
            UInt128 o=Orbit(Low(p));orbits.Add(o);p&=~o;
        }
        foreach(UInt128 o in orbits.OrderByDescending(Pop)){
            int x=Low(o);path[0]=x;
            UInt128 step=B(x)|B(neg[x]);
            UInt128 adds=B(sum[x,x])|B(sum[neg[x],neg[x]]);
            if(Pop(step)<k && Search(Pop(step),pool&~step&~adds,1|step,adds)){hits++;return;}
            pool&=~o;
        }
        return;
    }
    static int B32(int i)=>1<<i;
    IEnumerable<int[]> Types(int m,int last){
        if(m==1){yield return Array.Empty<int>();yield break;}
        for(int a=2;a<=m;a++)if(a%last==0 && m%a==0)
            foreach(var tail in Types(m/a,a))yield return (new[]{a}).Concat(tail).ToArray();
    }
    public void Run(int target,int start,int end,int prev,bool cyclic){
        k=target;
        for(n=start;n<=end;n++){
            lower=Math.Max(1,n-prev);
            foreach(var t in Types(n,1)){
                if(!cyclic && t.Length==1)continue;
                Test(t);
                Output($"{k} {n} {string.Join("x",t)} {count} {hits}");
            }
        }
    }
}

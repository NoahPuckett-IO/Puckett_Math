using System;
using System.Numerics;
using System.Linq;
using System.Collections.Generic;

// Exhaust all invariant-factor decompositions. Coordinates are mixed-radix.
public class Abelian112 {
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
    void Search(int d,UInt128 p,UInt128 blocked){
        if(d>=lower) {
            count++;
            if(!Extends(full&~blocked,k-1,blocked)){
                hits++;
                string key=string.Join(",",path.Take(d).OrderBy(x=>x));
                if(rad.Length==1){
                    key=Enumerable.Range(1,n-1).Where(t=>Gcd(t,n)==1)
                        .Select(t=>string.Join(",",path.Take(d).Select(x=>x*t%n).OrderBy(x=>x)))
                        .OrderBy(z=>z,StringComparer.Ordinal).First();
                }
                classes.Add(key);
            }
        }
        if(d==k-1)return;
        while(p!=0 && d+Pop(p)>=lower){
            int x=Low(p);p&=p-1;
            UInt128 q=p&~ban[x];
            for(int i=0;i<d;i++)q&=~clash[x,path[i]];
            path[d]=x;
            Search(d+1,q,blocked|B(x)|B(neg[x]));
        }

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
            if(x!=neg[x])pool|=B(x);
            ban[x]=B(x)|B(neg[x])|B(sum[x,x]);
            for(int y=0;y<n;y++){
                if(sum[y,y]==x)ban[x]|=B(y);
                clash[x,y]=B(sum[x,y])|B(sum[x,neg[y]])|B(sum[y,neg[x]]);
                for(int mask=1;mask<256;mask++)if((mask&B32(y%8))!=0)
                    perm[(x<<12)+(y/8)*256+mask]|=B(sum[x,y]);
            }
        }
        var orbits=new List<UInt128>();
        for(UInt128 p=pool;p!=0;){
            UInt128 o=Orbit(Low(p));orbits.Add(o);p&=~o;
        }
        foreach(UInt128 o in orbits.OrderByDescending(Pop)){
            int x=Low(o);path[0]=x;
            Search(1,pool&~ban[x],1|B(x)|B(neg[x]));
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
            lower=Math.Max(1,(n-prev+1)/2);
            foreach(var t in Types(n,1)){
                if(!cyclic && t.Length==1)continue;
                Test(t);
                Output($"{k} {n} {string.Join("x",t)} {count} {hits} {classes.Count} {string.Join(";",classes.OrderBy(z=>z,StringComparer.Ordinal))}");
            }
        }
    }
}

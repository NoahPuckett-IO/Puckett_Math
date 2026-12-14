using System;
using System.Numerics;
using System.Linq;
public class Cyclic112 {
    int n,k;
    UInt128 all;
    UInt128[] adj, forbidden, bit;
    UInt128[,] pair;
    int[] chosen;
    long checkedSets;
    static int Low(UInt128 x) => (int)UInt128.TrailingZeroCount(x);
    static int Count(UInt128 x) => (int)UInt128.PopCount(x);
    static int Gcd(int a,int b) => b==0?a:Gcd(b,a%b);
    UInt128 Shift(UInt128 x,int i) => ((x<<i)|(x>>(n-i)))&all;
    bool Independent(UInt128 p,int r) {
        while(Count(p)>=r) {
            if(r==1)return true;
            int j=Low(p);
            p&=p-1;
            if(Independent(p&adj[j],r-1))return true;
        }
        return false;
    }
    bool Check(int len,UInt128 edges) {
        checkedSets++;
        UInt128 c=all^(edges|1);
        // An independent set translates to one containing vertex zero.
        UInt128 p=c;
        while(p!=0) {
            int j=Low(p);
            p&=p-1;
            adj[j]=Shift(c,j);
        }
        if(Independent(c,k-1))return false;
        Console.WriteLine($"FOUND {k} {n}: {string.Join(",",chosen.Take(len))}");
        return true;
    }
    bool Visit(int len, UInt128 candidates, UInt128 edges, int minSize) {
        if(len==k-1)return Check(len,edges);
        if(len>=minSize && Check(len,edges))return true;
        while(candidates!=0) {
            if(len+Count(candidates)<minSize)break;
            int x=Low(candidates);
            candidates&=candidates-1;
            UInt128 next=candidates&~forbidden[x];
            for(int i=0;i<len;i++)next&=~pair[x,chosen[i]];
            chosen[len]=x;
            if(Visit(len+1,next,edges|bit[x]|bit[n-x],minSize))return true;
        }
        return false;
    }
    public bool Run(int order,int target,int previousUpper) {
        n=order;k=target;checkedSets=0;
        if(n<3||n>=128||k<3)throw new ArgumentException();
        all=((UInt128)1<<n)-1;
        adj=new UInt128[n];bit=new UInt128[n];chosen=new int[k];
        forbidden=new UInt128[n];pair=new UInt128[n,n];
        for(int i=0;i<n;i++)bit[i]=(UInt128)1<<i;
        UInt128 pool=all-1;
        if(n%2==0)pool^=bit[n/2];
        for(int i=1;i<n;i++) {
            forbidden[i]=bit[n-i]|bit[2*i%n]|bit[i];
            for(int j=1;j<n;j++) {
                if(2*j%n==i)forbidden[i]|=bit[j];
                pair[i,j]=bit[(i+j)%n]|bit[(i-j+n)%n]|bit[(j-i+n)%n];
            }
        }
        int minSize=Math.Max(1,(n-previousUpper+1)/2);
        if(minSize<=k-1)
        for(int g=1;g<n;g++)if(n%g==0 && (pool&bit[g])!=0) {
            chosen[0]=g;
            if(Visit(1,pool&~forbidden[g],bit[g]|bit[n-g],minSize))return true;
            for(int i=1;i<n;i++)if(Gcd(n,i)==g)pool&=~bit[i];
        }
        Console.WriteLine($"excluded k={k} n={n} checked={checkedSets}");
        return false;
    }
}

using System;
using System.Linq;
using System.Numerics;
using System.Collections.Generic;

// C_a x C_b with the first coordinate changing fastest. No orbit pruning.
public class Survey {
    int n,a,b;
    ulong full;
    ulong[,] add,sub,third;
    ulong[] diag;
    static ulong B(int x)=>1UL<<x;
    static int Pop(ulong x)=>BitOperations.PopCount(x);
    static int Low(ulong x)=>BitOperations.TrailingZeroCount(x);
    int Plus(int x,int y)=>((x%a+y%a)%a)+a*((x/a+y/a)%b);
    int Minus(int x,int y)=>((x%a+a-y%a)%a)+a*((x/a+b-y/a)%b);
    Dictionary<string,ulong> results=new Dictionary<string,ulong>();
    void Best(string name,ulong s,bool max){
        if(!results.ContainsKey(name) || (max? Pop(s)>Pop(results[name]):Pop(s)<Pop(results[name])))results[name]=s;
    }
    // mode 0: distinct unordered sums including doubles
    // mode 1: distinct unordered sums, distinct summands
    // mode 2: no three distinct terms in arithmetic progression
    void Pack(int mode,ulong s,ulong p,ulong sums,ulong excluded){
        string label=new[]{"Sidon","weak","APfree"}[mode];
        Best(label,s,true);
        if((s|excluded)==full)Best(label+"Sat",s,false);
        while(p!=0){
            int x=Low(p);p&=p-1;
            ulong fresh=mode==0?diag[x]:0, ban=excluded;
            for(ulong t=s;t!=0;t&=t-1){
                int y=Low(t);
                if(mode==2)ban|=third[x,y];
                else fresh|=add[x,y];
            }
            if((fresh&sums)!=0)continue;
            ulong next=s|B(x);
            if(mode!=2){
                // An outside z fails iff z+u is already represented, or
                // (for ordinary Sidon) 2z is already represented.
                ban=0;
                for(ulong t=full^next;t!=0;t&=t-1){
                    int z=Low(t);
                    ulong val=mode==0?diag[z]:0;
                    for(ulong r=next;r!=0;r&=r-1)val|=add[z,Low(r)];
                    if((val&(sums|fresh))!=0)ban|=B(z);
                }
            }
            Pack(mode,next,p&~ban,sums|fresh,ban);
        }
    }
    // mode 0 differences, 1 sums, 2 restricted sums
    bool Cover(int mode,int left,ulong s,ulong p,ulong values){
        if(values==full){
            Best(new[]{"difference","sum","restricted"}[mode],s,false);
            return true;
        }
        int d=Pop(s);
        int gain=mode==0?left*(2*d+left-1):left*(2*d+left+(mode==1?1:-1))/2;
        if(left==0 || Pop(values)+gain<n)return false;
        while(Pop(p)>=left){
            int x=Low(p);p&=p-1;
            ulong more=mode==1?diag[x]:0;
            for(ulong t=s;t!=0;t&=t-1){
                int y=Low(t);
                more|=mode==0?sub[x,y]|sub[y,x]:add[x,y];
            }
            if(Cover(mode,left-1,s|B(x),p,values|more))return true;
        }
        return false;
    }
    public string Run(int first,int second){
        a=first;b=second;n=a*b;
        if(n>=64)throw new Exception();
        full=B(n)-1;results.Clear();
        add=new ulong[n,n];sub=new ulong[n,n];third=new ulong[n,n];diag=new ulong[n];
        for(int x=0;x<n;x++){
            diag[x]=B(Plus(x,x));
            for(int y=0;y<n;y++){
                add[x,y]=B(Plus(x,y));sub[x,y]=B(Minus(x,y));
                for(int z=0;z<n;z++)if(z!=x && z!=y && x!=y &&
                   (Plus(x,x)==Plus(y,z)||Plus(y,y)==Plus(x,z)||Plus(z,z)==Plus(x,y)))
                    third[x,y]|=B(z);
            }
        }
        for(int mode=0;mode<3;mode++){
            Pack(mode,1,full-1,mode==0?1UL:0UL,0);
            for(int size=2;size<=n;size++)if(Cover(mode,size-1,1,full-1,mode==2?0UL:1UL))break;
        }
        return string.Join("\n",results.Select(e=>$"{a} {b} {e.Key} {Pop(e.Value)} "+string.Join(",",Enumerable.Range(0,n).Where(i=>(e.Value&B(i))!=0))));
    }
}

# PowerShell 7, one process. Store only forward neighbors.
$ErrorActionPreference='Stop'
Add-Type -CompilerOptions '/optimize' -TypeDefinition @"
using System;
using System.Collections.Generic;
using System.Numerics;
using System.Security.Cryptography;
public class Replay18 {
 const int n=18, limit=10;
 static int[] id=new int[1<<n];
 static int[] mask=new int[2];
 static List<int> row=new List<int>();
 static int root;
 static void Extend(int prefix,int left,int ones,uint state){
   if(ones>limit || ones+left<8 || ((prefix+1)<<left)-1<=root) return;
   if(BitOperations.PopCount(state)>limit)return;
   if(left==0){row.Add(id[prefix]);return;}
   for(int b=0;b<2;b++){
     uint x=state|(uint)mask[b];
     Extend(prefix*2+b,left-1,ones+b,x & ~unchecked(x-((state<<1)|1u)));
   }
 }
 public static string Run(){
   var words=new List<int>();
   for(int x=0;x<id.Length;x++){
     int w=BitOperations.PopCount((uint)x);
     if(w>=8 && w<=10){id[x]=words.Count;words.Add(x);}
   }
   int N=words.Count;
   var adj=new int[N][];
   var bytes=new byte[(N+7)/8];
   using var h=IncrementalHash.CreateHash(HashAlgorithmName.SHA256);
   long edges=0,tri=0;
   for(int i=0;i<N;i++){
     root=words[i];mask[0]=mask[1]=0;
     for(int p=0;p<n;p++)mask[(root>>(n-1-p))&1]|=1<<p;
     row.Clear();Extend(0,n,0,0);
     adj[i]=row.ToArray();edges+=row.Count;
     Array.Clear(bytes,0,bytes.Length);
     foreach(int j in row)bytes[j/8]|=(byte)(1<<(j%8));
     h.AppendData(bytes);
   }
   var mark=new int[N];
   var both=new List<int>();
   for(int i=0;i<N;i++){
     foreach(int v in adj[i])mark[v]=i+1;
     foreach(int j in adj[i]){
       both.Clear();
       foreach(int v in adj[j])if(mark[v]==i+1)both.Add(v);
       tri+=both.Count;
       for(int a=0;a<both.Count;a++)for(int b=a+1;b<both.Count;b++)
         if(Array.BinarySearch(adj[both[a]],both[b])>=0)
           throw new Exception($"K4 indices {i} {j} {both[a]} {both[b]}");
     }
   }
   return $"vertices={N} edges={edges} triangles={tri} K4=0 sha256={Convert.ToHexString(h.GetHashAndReset()).ToLowerInvariant()}";
 }
}
"@
[Replay18]::Run()


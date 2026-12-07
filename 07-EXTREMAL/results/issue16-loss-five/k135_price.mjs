// Componentwise minimal choices suffice for a necessary per-vertex upper budget.
import { readFileSync } from 'node:fs';
import {sum,values,unique,encode,privateProfiles,lengths,admissibleLengths,rowImages,hasBan} from './round4-general/k73_private_profiles.mjs';

const phi = a => ((-a%4)+4)%4;
const add = (a,b) => a.map((v,i)=>v+b[i]);
const cache = new Map();
function minimal(rows) {
  const all=unique(rows);
  return all.filter(a => !all.some(b => b!==a && b.every((v,i)=>v<=a[i])));
}
function options(face, detailed=false) {
  const list = xs => xs.map(s=>encode([...s].map(Number))).sort((a,b)=>a-b);
  const P=list(face.P), U=list(face.U), high=[...P,...U];
  const key=JSON.stringify([P,U,face.ell,detailed]);
  if(cache.has(key))return cache.get(key);
  const subsets=Array.from({length:1<<high.length},(_,mask)=>{
    const cols=high.filter((_,i)=>mask>>i&1);
    return [cols.length,lengths(cols)];
  });
  const privateLoss=face.ell+sum(P.map(c=>sum(values[c])-8));
  const found=[];
  for(let e=Math.max(0,7-face.ell);4*(e-7)+5*face.ell<=9;e++) {
    const pc=e-P.length;
    if(pc<0)continue;
    for(const cols of privateProfiles(pc,privateLoss,0)) {
      for(const a of unique(rowImages.map(p=>cols.map(c=>p[c]).sort((x,y)=>x-y)))) {
        const len=lengths(a), cost=add(len,lengths(P)).map(phi);
        if(sum(cost)!==4*(e-7)+5*face.ell)continue;
        if(!subsets.every(([count,ls])=>admissibleLengths(pc+count,add(len,ls))))continue;
        if(hasBan([...high,...a]) || [...high,...a].filter(c=>c===63).length>1)continue;
        found.push(detailed?{cost,cols:a.map(c=>values[c].join('')),pc,z:0}:cost);
      }
    }
  }
  const out=detailed?[...new Map(found.map(r=>[r.cols.join(','),r])).values()]:minimal(found);
  cache.set(key,out);return out;
}
function screen(row) {
  const layers=row.faces.map(f=>({v:f.vertices,opts:options(f)}));
  if(layers.some(l=>l.opts.length===0))return 'no-face';
  const live=layers.filter(l=>!l.opts.some(a=>a.every(c=>c===0)))
                   .sort((a,b)=>a.opts.length-b.opts.length);
  const dead=new Set();
  function visit(i,fees) {
    if(i===live.length)return true;
    const key=[i,...fees].join();
    if(dead.has(key))return false;
    const {v,opts}=live[i];
    for(const cost of opts) {
      const updated=[...fees];
      cost.forEach((c,j)=>{ updated[v[j]]+=c; });
      if(updated.every(c=>c<=3) && visit(i+1,updated))return true;
    }
    dead.add(key);return false;
  }
  return visit(0,row.fees)?'open':'row-cap';
}
const input=readFileSync(process.argv[2],'utf8').trim().split(/\r?\n/).map(JSON.parse);
if(process.argv[3]==='--profiles') {
  const c=input[Number(process.argv[4])];
  console.log(JSON.stringify({...c,pools:c.faces.map(f=>options(f,true))}));
  process.exit(0);
}
const start=Number(process.argv[3]??0),stop=Number(process.argv[4]??input.length);
for(let index=start;index<stop;index++) {
  console.log(JSON.stringify({index,J:input[index].J,vertices:input[index].k,result:screen(input[index])}));
}

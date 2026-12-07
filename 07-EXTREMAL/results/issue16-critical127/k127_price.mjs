// Face and row tests for every embedded k=127 core at unit projection-price slack.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {sum,values,unique,encode,privateProfiles,lengths,admissibleLengths,rowImages,hasBan}
  from './k73_private_profiles.mjs';

const phi = a => ((-a%4)+4)%4;
const add = (a,b) => a.map((x,i)=>x+b[i]);
const code = row => row.map(s=>encode([...s].map(Number))).sort((a,b)=>a-b);
const cache = new Map();

function minimum(rows) {
  const entries=unique(rows);
  return entries.filter(a=>!entries.some(b=>b!==a && b.every((v,i)=>v<=a[i])));
}

function options(face,spare,detail=false) {
  const P=code(face.P), U=code(face.U);
  const key=JSON.stringify([P,U,face.ell,face.gap,spare,detail]);
  if(cache.has(key))return cache.get(key);
  const high=P.concat(U), selected=lengths(P);
  const subsets=Array.from({length:1<<high.length},(_,mask)=>{
    const cols=high.filter((_,i)=>mask>>i&1);
    return [cols.length,lengths(cols)];
  });
  const loss=face.ell+sum(P.map(c=>sum(values[c])-8));
  const kept=[];
  for(let e=Math.max(0,7-face.ell);4*(e-7)+5*face.ell<=9+4*spare;e++) {
    const pc=e-P.length;
    if(pc<0)continue;
    for(const privateSet of privateProfiles(pc,loss,face.gap)) {
      const forms=unique(rowImages.map(p=>privateSet.map(c=>p[c]).sort((a,b)=>a-b)));
      for(const cols of forms) {
        const len=lengths(cols);
        const costs=add(len,selected).map(phi);
        const z=(4*(e-7)+5*face.ell-sum(costs))/4;
        if(!Number.isInteger(z) || z<0 || z>spare)continue;
        if(!subsets.every(([count,ls])=>admissibleLengths(pc+count,add(len,ls))))continue;
        const all=high.concat(cols);
        if(all.filter(c=>c===63).length>1 || hasBan(all))continue;
        kept.push(detail?{pc,cost:costs,z,cols:cols.map(c=>values[c].join('')),rows:len}:[...costs,z]);
      }
    }
  }
  const result=detail?[...new Map(kept.map(r=>[r.cols.join(','),r])).values()]:minimum(kept);
  cache.set(key,result);
  return result;
}

function screen(row) {
  const relevant=[];
  for(const face of row.faces) {
    const opts=options(face,row.spare);
    if(!opts.length)return 'no-face';
    if(!opts.some(a=>a.every(x=>x===0)))relevant.push({v:face.vertices,opts});
  }
  relevant.sort((x,y)=>x.opts.length-y.opts.length);
  const dead=new Set();
  function solve(i,fees,z) {
    if(z+sum(fees.map(f=>Math.floor(f/4)))>row.spare)return false;
    if(i===relevant.length)return true;
    const key=[i,z,...fees].join(',');
    if(dead.has(key))return false;
    const {v,opts}=relevant[i];
    for(const a of opts) {
      const w=[...fees];
      v.forEach((point,j)=>w[point]+=a[j]);
      if(solve(i+1,w,z+a[3]))return true;
    }
    dead.add(key);
    return false;
  }
  return solve(0,row.fees,0)?'open':'row-cap';
}

const [file, mode, arg, stopArg]=process.argv.slice(2);
const records=readFileSync(file,'utf8').trim().split(/\r?\n/);
if(mode==='--profiles') {
  const row=JSON.parse(records[Number(arg)]);
  console.log(JSON.stringify({...row,pools:row.faces.map(f=>options(f,row.spare,true))}));
} else {
  assert(mode===undefined || mode==='--range');
  const start=Number(arg??0), stop=Number(stopArg??records.length);
  for(let i=start;i<Math.min(records.length,stop);i++) {
    const row=JSON.parse(records[i]);
    console.log(JSON.stringify({i,profile:row.profile,graph:row.graph,k:row.k,status:screen(row)}));
  }
}

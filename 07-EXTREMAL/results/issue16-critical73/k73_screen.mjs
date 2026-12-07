// Combine hereditary three-row cuts, local price, row charges and the global alphabet cap.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {sum,values,unique,encode,ranks,charge,privateProfiles,lengths,admissibleLengths,rowImages,hasBan} from './k73_private_profiles.mjs';

const phi4=a=>((-a%4)+4)%4;
const add=(a,b)=>a.map((v,i)=>v+b[i]);
const poolCache=new Map();
function pool(face,spare,detail=false) {
  const P=face.P.map(c=>encode([...c].map(Number))).sort((a,b)=>a-b);
  const U=face.U.map(c=>encode([...c].map(Number))).sort((a,b)=>a-b);
  const key=JSON.stringify([P,U,face.ell,face.gap,spare,detail]);
  if(poolCache.has(key))return poolCache.get(key);
  const high=P.concat(U);
  const subsets=Array.from({length:1<<high.length},(_,mask)=>{
    const cols=high.filter((_,i)=>mask>>i&1);
    return [cols.length,lengths(cols)];
  });
  const selected=lengths(P);
  const privateLoss=face.ell+sum(P.map(c=>sum(values[c])-8));
  const out=new Map();
  for(let e=Math.max(0,7-face.ell);4*(e-7)+5*face.ell<=9+4*spare;e++) {
    const pc=e-P.length;
    if(pc<0)continue;
    for(const col of privateProfiles(pc,privateLoss,face.gap)) {
      for(const a of unique(rowImages.map(p=>col.map(c=>p[c]).sort((x,y)=>x-y)))) {
        const len=lengths(a), cost=add(len,selected).map(phi4);
        const quad=4*(e-7)+5*face.ell-sum(cost);
        if(quad<0 || quad%4 || quad>4*spare)continue;
        if(!subsets.every(([extra,ls])=>admissibleLengths(pc+extra,add(len,ls))))continue;
        if(high.concat(a).filter(c=>c===63).length>1 || hasBan(high.concat(a)))continue;
        assert(sum(a.map(c=>charge[c]))<=face.gap);
        const k=detail?a.join(','):[pc,...cost,quad/4].join(',');
        out.set(k,{pc,cost,z:quad/4,...(detail?{cols:a.map(c=>values[c].join('')),rows:len}:{})});
      }
    }
  }
  const result=[...out.values()];
  poolCache.set(key,result);
  return result;
}

function check(case_) {
  const {k,columns,fees,spare}=case_;
  const cap=k===4?89:260;
  let states=new Map([[fees.join(','),{q:columns.length,fees,z:0}]]);
  const layers=[];
  for(const face of case_.faces) {
    const opts=pool(face,spare);
    const next=new Map();
    for(const {q,fees:previous,z} of states.values()) {
      for(const opt of opts) {
        if(4*(q+opt.pc)>cap || z+opt.z>spare)continue;
        const updated=[...previous];
        face.vertices.forEach((v,i)=>updated[v]+=opt.cost[i]);
        const carries=sum(updated.map(v=>Math.max(0,Math.ceil((v-3)/4))));
        if(carries+z+opt.z>spare)continue;
        const key=[q+opt.pc,z+opt.z,...updated].join(',');
        next.set(key,{q:q+opt.pc,fees:updated,z:z+opt.z});
      }
    }
    states=next;layers.push({choices:opts.length,states:states.size});
    if(!states.size)break;
  }
  const left=[...states.values()].filter(({q,fees})=>4*q+sum(fees.map(v=>phi4(1+v)))<=cap);
  return {k,columns,rank_gap:case_.rank_gap,spare,layers,states:left.length,example:left[0]};
}

const source=fileURLToPath(new URL('k73_skeletons.py',import.meta.url));
const candidates=JSON.parse(execFileSync('python',['-B',source]));
const argument=process.argv[2];
if(argument==='--profiles') {
  const index=Number(process.argv[3]);
  const c=candidates[index];
  console.log(JSON.stringify({...c,pools:c.faces.map(f=>pool(f,c.spare,true))}));
} else {
  const cases=argument===undefined?candidates:[candidates[Number(argument)]];
  console.log(JSON.stringify(cases.map(check)));
}

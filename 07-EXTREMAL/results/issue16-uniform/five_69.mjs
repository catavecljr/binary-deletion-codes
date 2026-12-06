// Enumerate three-row multiplicities and the six exterior faces in the five-row endpoint.
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

const read = name => readFileSync(new URL(name, import.meta.url), 'utf8');
const inputs = JSON.parse(read('five-69-inputs.json'));
const rowPermutations = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const sum = a => a.reduce((x,y) => x+y, 0);
const order = a => [...a].sort((x,y) => x-y);
const unique = rows => [...new Map(rows.map(v => [v.join(','), v])).values()];
const encode = ([a,b,c]) => (a-1)*16+(b-1)*4+c-1;
const values = Array.from({length:64}, (_,n) => [1+(n>>4),1+((n>>2)&3),1+(n&3)]);
const rowImages = rowPermutations.map(p => values.map(v => encode(p.map(i => v[i]))));
const label = n => values[n].join('');
const profile = cols => [...cols].sort((a,b) => a-b).map(label).join(' ');
const ranks = values.map(v => {
  const [x,y,z]=order(v);
  return x+y+z>8 ? x*y : y+2*x-2;
});
const charge = values.map((v,i) => ranks[i]-4*(sum(v)-8));
const subcolumns = values.map(v => values.flatMap((u,i) => u.every((x,k)=>x<=v[k]) ? [i] : []));
const banSet = new Map();
for (const raw of Object.keys(inputs.sources)) {
  const core = raw.split(' ').map(s => encode([...s].map(Number)));
  for (const image of rowImages) {
    const b = core.map(c => image[c]).sort((x,y)=>x-y);
    banSet.set(b.join(','), b);
  }
}
const orderedBans = [...banSet.values()].sort((a,b)=>a.length-b.length);

function hasBan(cols) {
  const masks = new Uint16Array(64);
  for (let i=0; i<cols.length; i++) {
    for (const c of subcolumns[cols[i]]) masks[c] |= 1<<i;
  }
  function inject(b,i,used) {
    if (i===b.length) return true;
    let free = masks[b[i]] & ~used;
    while (free) {
      const bit=free & -free;
      if (inject(b,i+1,used|bit)) return true;
      free ^= bit;
    }
    return false;
  }
  for (const b of orderedBans) {
    if (b.length>cols.length) break;
    if (b.every(c=>masks[c]) && inject(b,0,0)) return true;
  }
  return false;
}

const columnTypes = values.map((v,c)=>({c, deficit:12-sum(v), charge:charge[c]}))
                          .sort((a,b)=>a.deficit-b.deficit);
const privateCache = new Map();
function privateProfiles(e,loss,allowance) {
  const cacheKey=[e,loss,allowance].join(',');
  if (privateCache.has(cacheKey)) return privateCache.get(cacheKey);
  const kept=[], seen=new Set();
  function visit(start,cols,slots,deficit,left) {
    if (!slots) {
      if (deficit) return;
      const sorted=[...cols].sort((a,b)=>a-b);
      if (seen.has(sorted.join(','))) return;
      for (const image of rowImages) seen.add(cols.map(c=>image[c]).sort((a,b)=>a-b).join(','));
      if (!hasBan(cols)) kept.push(sorted);
      return;
    }
    for (let i=start;i<columnTypes.length;i++) {
      const t=columnTypes[i];
      if (slots*t.deficit>deficit) break;
      if (t.charge>left) continue;
      // Two full columns would themselves force a common subsequence of length five.
      visit(i+(t.c===63?1:0),[...cols,t.c],slots-1,deficit-t.deficit,left-t.charge);
    }
  }
  visit(0,[],e,4*e-16+loss,allowance);
  privateCache.set(cacheKey,kept);
  return kept;
}

function lengths(cols) {
  return [0,1,2].map(i=>sum(cols.map(c=>values[c][i])));
}
function extendsByFullEdges(count,n,v) {
  const d=v.map(x=>Math.max(0,Math.ceil((n-x)/4)));
  return Math.max(...d)<=count && sum(d)<=2*count;
}
function admissibleLengths(q,v) {
  const g=sum(v)-8*q;
  if (g>16 || (g===16 && q<7)) return false;
  if (g===16 && q===7 && order(v).join()!=='16,28,28') return false;
  if (g===16 && q===8 && v.every(x=>x%4!==0)) return false;
  if (q<=10 && extendsByFullEdges(10-q,32,v)) return false;
  if (q<9 && extendsByFullEdges(9-q,29,v)) return false;
  return true;
}
const localCache=new Map();
function localLengths(e,loss,high) {
  const cacheKey=[e,loss,...high].join(',');
  if (localCache.has(cacheKey)) return localCache.get(cacheKey);
  const left=4*loss-sum(high.map(c=>ranks[c]));
  const subvectors=[];
  for (let mask=0;mask<1<<high.length;mask++) {
    const chosen=high.filter((_,i)=>(mask>>i)&1);
    subvectors.push([e+chosen.length,lengths(chosen)]);
  }
  const possible=[];
  for (const cols of privateProfiles(e,loss,left)) {
    const images=unique(rowImages.map(p=>cols.map(c=>p[c]).sort((a,b)=>a-b)));
    for (const v of images) {
      const all=v.concat(high), sizes=lengths(v);
      if (all.filter(c=>c===63).length>1) continue;
      if (!subvectors.every(([q,add])=>admissibleLengths(q,sizes.map((n,i)=>n+add[i])))) continue;
      if (!hasBan(all)) possible.push(sizes);
    }
  }
  const out=unique(possible);
  localCache.set(cacheKey,out);
  return out;
}
const watts=[0,1,2,3];
function innerBlocks(Q) {
  const answers=[];
  for (const family of inputs.families) {
    if (family.alphabet_min>Q) continue;
    const cols=family.columns.map(c=>[...c].map(Number));
    const faces=watts.map(o=>watts.filter(i=>i!==o));
    function visit(o,spare,b) {
      if (o===4) {
        if (spare) return;
        const gap=27-Q;
        if (Math.min(...b)<142-84-4*gap) return;
        if (b.filter(x=>x%4===2).length<5-2*gap) return;
        answers.push(order(b));
        return;
      }
      const f=faces[o], projected=cols.map(c=>encode(f.map(i=>c[i])));
      for (let x=0;x<=spare;x++) {
        const e=family.private_alphabet_min[o]+x;
        for (const row of localLengths(e,family.face_deficits[o],projected)) {
          const next=[...b];
          f.forEach((i,j)=>{next[i]+=row[j];});
          visit(o+1,spare-x,next);
        }
      }
    }
    visit(0,Q-family.alphabet_min,watts.map(i=>sum(cols.map(c=>c[i]))));
  }
  return unique(answers);
}

const faces=[[0,1,4],[0,2,4],[0,3,4],[1,2,4],[1,3,4],[2,3,4]];
const vertices=[0,1,2,3,4];
const edgeTypes=vertices.flatMap((i,z)=>vertices.slice(z+1).map(j=>[i,j]));
function budgets(total) {
  const all=[];
  function chooseFaces(z,spare,weights) {
    if (z<6) {
      for (let d=0;d<=spare;d++) chooseFaces(z+1,spare-d,[...weights,7+d]);
      return;
    }
    const F=faces.map((f,i)=>[f,weights[i]]).sort((x,y)=>x[1]-y[1]);
    function sparse(start,remaining,edges) {
      if (!remaining) { all.push({faces:F,edges}); return; }
      for (let i=start;i<edgeTypes.length;i++) sparse(i,remaining-1,[...edges,edgeTypes[i]]);
    }
    sparse(0,spare,[]);
  }
  chooseFaces(0,total,[]);
  return all;
}
function fits(b,budget,table) {
  const need=[...b,0].map(n=>142-n);
  for (const edge of budget.edges) for (const i of edge) need[i]-=4;
  const F=budget.faces;
  if (F.some(([,e])=>!table.get(e).length)) return false;
  const ranges=Array.from({length:7},()=>vertices.map(()=>[0,0]));
  for (let z=5;z>=0;z--) {
    const [f,e]=F[z], t=table.get(e).flat(), l=Math.min(...t), h=Math.max(...t);
    for (const i of vertices) {
      ranges[z][i]=[ranges[z+1][i][0]+(f.includes(i)?l:0),ranges[z+1][i][1]+(f.includes(i)?h:0)];
    }
  }
  function visit(z,remaining) {
    if (remaining.some((n,i)=>n<ranges[z][i][0]||n>ranges[z][i][1])) return false;
    if (z===6) return true;
    const [f,e]=F[z];
    for (const v of table.get(e)) {
      const next=[...remaining];
      f.forEach((i,j)=>{next[i]-=v[j];});
      if (visit(z+1,next)) return true;
    }
    return false;
  }
  return visit(0,need);
}

const exceptions9=new Set(['26,26,36','26,28,34','26,31,31']);
const targets=[], exterior=new Map();
for (let e=7;e<=10;e++) {
  const allowed=[];
  for (const cols of privateProfiles(e,0,0)) {
    const v=order(lengths(cols));
    if (!admissibleLengths(e,v)) continue;
    const eight=e===8 && !(v[0]<=20 && v[1]>=28) && v.join()!=='23,28,29';
    if (eight || (e===9 && exceptions9.has(v.join()))) {
      targets.push({e,lengths:v,profile:profile(cols)});
    } else {
      allowed.push(...rowPermutations.map(p=>p.map(i=>v[i])));
    }
  }
  exterior.set(e,unique(allowed));
}
function canonProjection(s) {
  const cols=s.split(' ').map(z=>encode([...z].map(Number)));
  return rowImages.map(p=>profile(cols.map(c=>p[c]))).sort()[0];
}
const requested=read('five-69-queries.jsonl').trim().split(/\r?\n/).map(JSON.parse);
const comparisonKey=r=>[r.e,r.lengths.join(','),canonProjection(r.profile)].join('|');
assert.deepEqual(targets.map(comparisonKey).sort(),requested.map(comparisonKey).sort());
const output=[];
for (const Q of [24,25,26]) {
  const inner=innerBlocks(Q), candidates=budgets(27-Q);
  const survivors=inner.filter(b=>candidates.some(t=>fits(b,t,exterior)));
  output.push({Q,inner_lengths:inner.length,budgets:candidates.length,survivors});
}
assert.deepEqual(output.map(r=>r.inner_lengths),[12,162,47]);
assert(output.every(r=>r.survivors.length===0));
console.log(JSON.stringify({certified_bans:Object.keys(inputs.sources).length,inner_orbits:inputs.families.length,
  queries:[8,9].map(e=>[e,targets.filter(r=>r.e===e).length]),output}));

// Screen arbitrary two-defect quartets against the conjectural seven-quarters bound.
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
const extra=read('five-69-queries.jsonl').trim().split(/\r?\n/).map(JSON.parse);
assert.equal(extra.length,22);
for (const raw of [...Object.keys(inputs.sources),...extra.map(r=>r.profile)]) {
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
        if(sum(b.map(x=>(4-x%4)%4))>4*(Q-28)+14) {
          answers.push([family.columns.join(' '),...order(b)]);
        }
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

const output=[];
for(const Q of [24,25,26]) {
  const rows=innerBlocks(Q), counts={};
  for(const [f] of rows) counts[f]=(counts[f]??0)+1;
  if(process.argv.includes('--rows')) {
    for(const [high,...lengths] of rows) console.log(JSON.stringify({Q,high,lengths}));
  }
  assert(rows.every(([f])=>f.includes(' ')));
  output.push({Q,count:rows.length,counts});
}
assert.deepEqual(output.map(x=>x.count),[36,581,783]);
if(!process.argv.includes('--rows')) console.log(JSON.stringify(output));

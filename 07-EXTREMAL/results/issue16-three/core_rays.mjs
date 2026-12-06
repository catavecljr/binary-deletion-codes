// Enumerate all rank-admissible rays that begin by maxT. The final argument
// optionally writes the full (including excluded) ray ledger and per-t inputs.
import fs from 'node:fs';
import path from 'node:path';

const maxT = Number(process.argv[2] ?? 2);
const out = process.argv[3];
const raysOnly = process.argv[4] === '--rays-only';
if (!Number.isInteger(maxT) || maxT < 0 || maxT > 10) throw Error("Expected 0..10");
if (out) fs.mkdirSync(out,{recursive:true});

const perms = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const shuffle = (c,p) => p.map(i => c[i]).join('');
const mass = c => [...c].reduce((s,v)=>s+Number(v),0);
const heavy = (a,b) => mass(b)-mass(a) || (a<b?1:a>b?-1:0);
const dense = [];
for (let a=1;a<=4;a++) for(let b=1;b<=4;b++) for(let c=1;c<=4;c++) {
    const col = ''+a+b+c;
    const [x,y] = [a,b,c].sort((u,v)=>u-v);
    const e=a+b+c-8;
    const k=e>0?x*y:y+2*x-2;
    if (k-4*e<=4) dense.push({col,e,slack:k-4*e,d:[4-a,4-b,4-c]});
}

// Exact UNSAT lower-order profiles in the PR18 checked artifact
// d8e6942c8ff1f9321927f5e8dd5f16277523bf10, cores.txt and profiles.stdout.
const lower = ['444 444','244 434 444','344 434 444'];
const four = [
    '443 434 344 433','443 434 344 442','443 434 434 334','443 443 334 334',
    '443 443 344 433','443 443 434 334','443 443 434 343','443 443 434 434',
    '443 443 443 334','443 443 443 344','443 443 443 434','444 344 433 433',
    '444 443 334 334','444 443 443 334','444 443 443 443'
];
function supersets(patterns) {
    const set=new Map();
    for (const src of patterns) for (const p of perms) {
        const options=src.split(' ').map(c=>shuffle(c,p)).map(c=>dense.filter(t=>
            [...c].every((x,i)=>x<=t.col[i])).map(t=>t.col));
        function choose(cols) {
            if (cols.length===options.length) {
                const key=[...cols].sort().join(' ');
                if(!set.has(key)) set.set(key,src);
            } else for(const c of options[cols.length]) choose([...cols,c]);
        }
        choose([]);
    }
    return set;
}
const bad=supersets([...lower,...four]);
function excluded(core) {
    const a=[...core].sort();
    for(let i=0;i<a.length;i++) for(let j=i+1;j<a.length;j++) {
        const b=a[i]+' '+a[j];
        if(bad.has(b)) return bad.get(b);
        for(let k=j+1;k<a.length;k++) {
            const c=b+' '+a[k];
            if(bad.has(c)) return bad.get(c);
            for(let l=k+1;l<a.length;l++) {
                const d=c+' '+a[l];
                if(bad.has(d)) return bad.get(d);
            }
        }
    }
    return null;
}

const rowTypes = Object.fromEntries(dense.map(t=>[t.col,perms.map(p=>shuffle(t.col,p))]));
const sparseTypes = ['',...new Set(perms.map(p=>shuffle('034',p)))];
const cap=3+4*maxT, rays=new Map();
let acceptedOrdered=0;
function save(core, sparse, d) {
    if (!d.every(v=>v%4===3)) return;
    const starts=d.map(v=>(v-3)/4);
    const first=Math.max(...starts);
    let key=null, chosen;
    for(let k=0;k<6;k++) {
        const cols=core.map(c=>rowTypes[c][k]).sort(heavy);
        const edge=sparse?shuffle(sparse,perms[k]):'';
        const candidate=cols.join(' ')+'|'+edge;
        if(key===null || candidate<key) {
            key=candidate;
            chosen={core:cols,sparse:edge,first,
                full_missing_row:perms[k].map(i=>first-starts[i])};
        }
    }
    acceptedOrdered++;
    if(!rays.has(key)) {
        chosen.forbidden=excluded(chosen.core);
        rays.set(key,chosen);
    }
}
for(const sparse of sparseTypes) {
    const e=sparse?16:15, budget=sparse?0:4;
    const startD=sparse?[...sparse].map(c=>4-Number(c)):[0,0,0];
    const used=[];
    function visit(start,remaining,slack,d) {
        if(remaining===0) save(used,sparse,d);
        for(let j=start;j<dense.length;j++) {
            const t=dense[j];
            if(t.e>remaining || t.slack>slack) continue;
            const nd=[d[0]+t.d[0],d[1]+t.d[1],d[2]+t.d[2]];
            if(nd[0]>cap || nd[1]>cap || nd[2]>cap) continue;
            used.push(t.col);
            visit(j,remaining-t.e,slack-t.slack,nd);
            used.pop();
        }
    }
    if(startD.every(v=>v<=cap)) visit(0,e,budget,startD);
}
const ledger=[...rays.values()].sort((a,b)=>a.first-b.first ||
    a.core.join(' ').localeCompare(b.core.join(' ')) || a.sparse.localeCompare(b.sparse));
if(out) fs.writeFileSync(path.join(out,'rays.jsonl'),ledger.map(r=>JSON.stringify(r)+'\n').join(''));
const allCores=new Set();
for(let t=0;t<=maxT;t++) {
    let rank=0, survivors=0;
    const distinct=new Set(), full=[];
    for(const ray of ledger) if(ray.first<=t) {
        rank++;
        if(ray.forbidden) continue;
        const cols=[...ray.core,...(ray.sparse?[ray.sparse]:[])];
        ray.full_missing_row.forEach((v,i)=>{
            const c=['044','404','440'][i];
            for(let j=0;j<v+t-ray.first;j++) cols.push(c);
        });
        if(cols.length!==6+3*t || ![0,1,2].every(i=>
            cols.reduce((n,c)=>n+Number(c[i]),0)===21+8*t)) throw Error('Row balance');
        survivors++;
        full.push(cols.join(' '));
        distinct.add(ray.core.join(' '));
    }
    for(const d of distinct) allCores.add(d);
    console.log(JSON.stringify({q:6+3*t,t,rank,survivors,dense_cores:distinct.size}));
    if(out && !raysOnly) {
        fs.writeFileSync(path.join(out,'q'+(6+3*t)+'.txt'),full.map(s=>s+'\n').join(''));
        fs.writeFileSync(path.join(out,'q'+(6+3*t)+'-cores.txt'),[...distinct].map(s=>s+'\n').join(''));
    }
}
console.log(JSON.stringify({max_t:maxT,rays:rays.size,labeled_row_rays:acceptedOrdered,
                            surviving_cores_across_t:allCores.size}));

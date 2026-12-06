"""Replay the complete h=7 branch from all 540 high-column orbits."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import json
from h7_deficits import find_layouts, matches, profiles, remainder_tests
from h7_match import Target, check_injection, columns
from h7_shapes import budgets, orbit_lists
from h7_sources import load_archives


HERE=Path(__file__).resolve().parent


TRIPLE=tuple(permutations(range(3)))


QUAD=tuple(permutations(range(4)))


def fmt(p):return ' '.join(''.join(map(str,v)) for v in p)


@lru_cache(maxsize=65536)
def canonical(p):
    return min(tuple(sorted(tuple(c[j] for j in t) for c in p))
               for t in (TRIPLE if len(p[0])==3 else QUAD))


def sums(domains,target):
    pairs=defaultdict(list)
    for a,b in product(domains[0],domains[1]):
        key=tuple(t-x-y for t,x,y in zip(target,a,b))
        if min(key)>=0:pairs[key].append((a,b))
    for c,d in product(domains[2],domains[3]):
        key=tuple(x+y for x,y in zip(c,d))
        for a,b in pairs.get(key,()):yield (a,b,c,d)


def main():
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('--ci',type=Path,required=True)
    cli.add_argument('--repo',type=Path,required=True)
    cli.add_argument('--only-graph',type=int)
    cli.add_argument('--inputs-only',action='store_true')
    cli.add_argument('--no-hints',action='store_true')
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    base,end=load_archives(args.ci,args.repo)
    known={}
    hints=HERE/'h7-review-hints.jsonl'
    if not args.no_hints and hints.exists():
        for line in hints.read_text().splitlines():
            text,idx,rows,m=json.loads(line);p=columns(text)
            check_injection(base[idx],p,rows,m)
            known[p]=False
    assert len(base)==len(set(base))
    thin=tuple(sorted({tuple(sorted(tuple(c[j] for j in s) for c in p)) for p in base if len(p)<=3 for s in TRIPLE}))
    print(json.dumps(dict(bound_base=len(base),checked_hints=len(known),direct_final=len(end))),flush=True)
    if args.inputs_only:return
    @lru_cache(None)
    def allowed(p):
        k=canonical(tuple(sorted(p)))
        if k not in known:
            t=Target(k)
            known[k]=not any(t.embedding(go) for go in base)
        return known[k]
    @lru_cache(None)
    def domain(public,e,ell,slack):
        tests=remainder_tests(public,thin)
        layers=tuple(sum(max(0,sum(c)-8-j) for c in public) for j in range(4))
        out=defaultdict(list)
        for p,df,hs in profiles(e,ell,slack):
            if any(x+y>(4-j)**2 for j,(x,y) in enumerate(zip(hs,layers))):continue
            if not any(matches(s,p) for s in tests):out[df].append(p)
        return out
    @lru_cache(None)
    def valid(public,e,ell,slack,d):
        return [p for p in domain(public,e,ell,slack)[d] if allowed(p+public)]
    outer=Counter();coarse=0;families=0;all_spectra={};left_layouts=0
    for allcols in orbit_lists():
        public=tuple(allcols);b=budgets(public)
        outer['total']+=1
        if not b:continue
        graph=families;families+=1
        if args.only_graph is not None and graph!=args.only_graph:continue
        ell,emin,emax,slack=b
        ps=tuple(tuple(sorted(c[:i]+c[i+1:] for c in public)) for i in range(4))
        layouts=list(find_layouts(public,b,thin,0));coarse+=len(layouts);graphs=Counter();orbits_before=len(all_spectra)
        for e,edges,target in layouts:
            data=[(ps[i],e[i],ell[i],slack[i]) for i in range(4)]
            domains=[]
            for i,ds in enumerate(data):
                values=domain(*ds)
                domains.append({d[:i]+(0,)+d[i:]:d for d in values if all(x<=y for x,y in zip(d,target[:i]+target[i+1:]))})
            hit=False
            for combo in sums(domains,target):
                df=[domains[i][d] for i,d in enumerate(combo)]
                opts=[None]*4
                for i in sorted(range(4),key=lambda j:len(domain(*data[j])[df[j]])):
                    opts[i]=valid(*data[i],df[i])
                    if not opts[i]:break
                else:
                    hit=True
                    for selection in product(*opts):
                        full=public+tuple(c[:i]+(0,)+c[i:] for i,private in enumerate(selection) for c in private)
                        full+=tuple(tuple(4 if i in edge else 0 for i in range(4)) for edge in edges)
                        assert len(full)==25 and tuple(map(sum,zip(*full)))==(65,)*4
                        graphs['labeled']+=1
                        key=canonical(tuple(sorted(full)))
                        if key not in all_spectra:
                            t=Target(key)
                            for label,small in end.items():
                                m=t.embedding(small)
                                if m:
                                    check_injection(small,key,*m)
                                    all_spectra[key]=(label,m);break
                            else:raise ValueError(('missing final obstruction',graph,fmt(key)))
            if hit:graphs['layouts']+=1;left_layouts+=1
        print(json.dumps(dict(graph=graph,coarse=len(layouts),layouts=graphs['layouts'],labeled=graphs['labeled'],orbits=len(all_spectra)-orbits_before)),flush=True)
    if args.only_graph is None:
        assert (outer['total'],families,coarse,left_layouts,len(all_spectra))==(540,21,132,7,126)
    if args.out:args.out.write_text(''.join(json.dumps(dict(profile=fmt(q),source=k,rows=m[0],columns=m[1]),separators=(',',':'))+'\n'
        for q,(k,m) in sorted(all_spectra.items())),encoding='ascii')
    print(json.dumps(dict(outer=outer['total'],eligible=families,coarse=coarse,viable_layouts=left_layouts,complete_spectra=len(all_spectra),remaining=0)),flush=True)


if __name__ == '__main__':
    main()

"""Join the original data, exact reruns, hereditary injections, and open parameters."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys
from zipfile import ZipFile
from replay import HERE, RESULTS, archive
from decide import quartet,triple,verify
from q21_partition import anchors
sys.path[:0]=[str(RESULTS/"issue16-four-remaining/low-six"),str(RESULTS/"issue16-four-highs")]
from match import Target,check_injection,columns
from collect_four_high import orbit_count

H6=RESULTS/"issue16-four-remaining/h6-next"
PROBES=json.loads((HERE/"probes.json").read_bytes())


def query(i):
    p=PROBES[i]["profile"]
    if i==1:assert p==json.loads((H6/"next-query.json").read_bytes())["profile"]
    dest=Path("evidence/case")
    if len(p.split()[0])==4:
        r=quartet(p,Path("solver/bin"),dest,900)
    else:
        r=triple(p,"word",900,dest,Path("solver/bin"),Path("."))
    if r["status"]=="SAT":
        assert r["exit"]==10 and r["lcs"]==verify(p,r["words"]) and max(r["lcs"])<=4
    elif r["status"]=="UNSAT":
        assert (r["exit"],r["proof_exit"])==(20,0) and b"s VERIFIED" in (dest/"verify.stdout").read_bytes()
    else:assert r["status"]=="UNKNOWN"
    print(json.dumps(r))


def h6_inputs():
    for a in json.loads((H6/"archives.json").read_bytes()):
        if "repo_path" in a:
            assert sha256(Path(a["repo_path"]).read_bytes()).hexdigest()==a["sha256"]
        else:
            archive(a["archive"].removesuffix("-"+a["head"]+".zip"),a)


def aggregate(head):
    out=Path("evidence")
    sources=json.loads((HERE/"originals.json").read_bytes())
    def original(label):
        return ZipFile(archive(label,sources[label]))
    results={}
    for folder in Path("parts").glob("finite-replay-*"):
        assert (folder/"head.txt").read_text().strip()==head and int((folder/"replay.exit.txt").read_text())==0
        for file in folder.glob("*/result.json"):
            r=json.loads(file.read_bytes())
            name=r["label"]
            assert name not in results and (r["head"],r["run"],r["archive"],r["archive_sha256"])==tuple(sources[name][x] for x in ("head","run","id","sha256"))
            if r["status"]=="UNSAT":
                assert r["replay_exit"]==0 and int((file.parent/"recheck.exit.txt").read_text())==0
            results[name]=r
    assert set(results)=={k for k,v in sources.items() if v["role"] in {"anchor","order"}}
    report=dict(head=head,raw_archives=len(sources),replayed=len(results),
                original_status=dict(Counter(r["status"] for r in results.values())))
    with original("quartet-conclusions") as z:
        coverage=json.loads(z.read("coverage.json"))
        assert coverage["head"]==sources["quartet-conclusions"]["head"] and int(z.read("verify.exit.txt"))==0
        assert coverage["lifted_counts"]=={"7":5,"12":1,"14":6,"18":6,"19":19}
        for i,g in enumerate(coverage["lifted_groups"]):
            r=results[f"quartet-lift-{i}"]
            assert r["status"]==g["status"]=="UNSAT" and r["cnf"]==g["instance"]["sha256"]
        inj=[json.loads(l) for l in z.read("injections.jsonl").splitlines()]
        for x in inj:
            p=coverage["projections"][x["query"]]
            assert results[f"quartet-probe-{x['query']}"]["status"]==p["status"]==x["status"]=="UNSAT"
            check_injection(columns(p["profile"]),columns(x["table"]),x["rows"],x["labels"])
        assert len(inj)==30 and coverage["low_before_historical_decisions"]==89
        assert coverage["coverage"]=={"low":{"count":8,"remaining":[]},"six-1334":{"count":6,"remaining":[]}}
        report.update(curated_tables=coverage["lifted_counts"],q25_original_injections=len(inj))
    with original("quartet-follow-results") as z:
        f=json.loads(z.read("follow-results.json"))
        assert int(z.read("verify.exit.txt"))==0 and f["q14_three_universal_excluded"] and f["q18_needs_four_universal"]
        for i,row in enumerate(f["q21_checked"]):
            r=results[f"quartet-anchor-{i}"]
            assert row["status"]==r["status"] and row["cnf"]==r["cnf"]
            assert row["fixed"]==list(map(list,anchors()[i][0]))
        assert len(f["q21_checked"])==17
        report["q21_partitions"]=f["q21_by_status"]
        report["q21_excluded"]=f["q21_length57_excluded"]
        assert report["q21_excluded"]==(report["q21_partitions"].get("UNSAT",0)==17)
    for q in (14,18):
        with original(f"quartet-few-{q}") as z:
            assert int(z.read("check.exit.txt"))==0
            few=json.loads(z.read(f"{q}-summary.json"))
            assert len(few["universal_three"])==(9 if q==14 else 0)
    for i in (0,2,3,4,5):assert results[f"quartet-extra-{i}"]["status"]=="UNSAT"
    assert results["quartet-extra-1"]["status"]=="SAT"
    fresh=[]
    for i,item in enumerate(PROBES):
        p=Path("parts")/f"finite-probe-{i}-{head}"
        assert (p/"head.txt").read_text().strip()==head and int((p/"query.exit.txt").read_text())==0
        filename="decision.json" if len(item["profile"].split()[0])==4 else "result.json"
        r=json.loads((p/"case"/filename).read_bytes())
        assert item["profile"]==r["profile"]
        if r["status"]=="SAT":assert verify(r["profile"],r["words"])==r["lcs"] and max(r["lcs"])<=4
        if r["status"]=="UNSAT":assert (r["exit"],r["proof_exit"])==(20,0)
        fresh.append(r)
    report["new_probes"]=fresh
    double=RESULTS/"issue16-four-remaining/h6-double"
    queries=json.loads((double/"queries.json").read_bytes())
    assert [x["profile"] for x in queries]==[x["profile"] for x in fresh[3:7]]
    tables=[json.loads(s) for s in (double/"spectra.jsonl").read_text().splitlines()]
    matches=[json.loads(s) for s in (double/"spectra.coverage.jsonl").read_text().splitlines()]
    assert len(tables)==len(matches)==45
    strata={}
    for i,(table,record) in enumerate(zip(tables,matches)):
        assert record["index"]==i and len(record["hits"])==1
        hit=record["hits"][0]; idx=hit["query"]
        check_injection(columns(queries[idx]["profile"]),columns(table["profile"]),hit["rows"],hit["columns"])
        strata.setdefault(table["type"],Counter())[fresh[3+idx]["status"]]+=1
    report["q25_double"]=strata
    bdir=Path("parts")/f"finite-block-{head}"
    assert (bdir/"head.txt").read_text().strip()==head and int((bdir/"control.exit.txt").read_text())==0
    block=json.loads((bdir/"block/result.json").read_bytes())
    assert block["sha256"]=="edcef5573bc47fa1b4bdce016bc8c4962c781f31a727385d076fdb8ff438bfe4"
    if block["status"]!="UNKNOWN":
        assert int((bdir/"audit.exit.txt").read_text())==0
        if fresh[1]["status"]!="UNKNOWN":assert block["status"]==fresh[1]["status"]
    report["six_parallel"]=dict(general=fresh[1]["status"],blocks=block["status"],
                                excluded="UNSAT" in (fresh[1]["status"],block["status"]))
    audit={}
    for q,expected_count,old in ((12,765,24),(14,557,154)):
        with original(f"four-high-census-{q}") as z:
            raw=z.read("all-tables.txt")
            tables=raw.decode().splitlines()
            stats=json.loads(z.read("summary.json"))
            plan=json.loads(z.read("plan.json"))
            assert len(set(tables))==len(tables)==expected_count==stats["counts"]["tables"]
            assert sum(v["orbits"] for v in stats["shards"])==stats["counts"]["orbits"]==orbit_count()==7880456
            assert sorted(v["shard"] for v in stats["shards"])==list(range(32))
            assert sha256(raw).hexdigest()==stats["table_hash"]==plan["table_hash"]
        eliminated=set()
        # Recheck every planned row/letter injection that contributed to the original survey.
        for i,group in enumerate(plan["targets"]):
            r=results[f"four-high-proof-{q}-{i}"]
            assert r["profile"]==group["profile"]
            if r["status"]!="UNSAT":continue
            for j in group["targets"]:
                rows,labels=group["injections"][str(j)]
                check_injection(columns(group["profile"]),columns(tables[j]),rows,labels)
                eliminated.add(j)
        assert len(eliminated)==old
        with original(f"four-high-conclusions-{q}") as z:
            assert json.loads(z.read("survey.json"))["unsat_covered"]==old
            assert z.read("remaining.txt").decode().splitlines()==[v for j,v in enumerate(tables) if j not in eliminated]
        candidates={x["profile"] for x in fresh if x["status"]=="UNSAT"}
        candidates.update(plan["targets"][i]["profile"] for i in range(len(plan["targets"])) if results[f"four-high-proof-{q}-{i}"]["status"]=="UNSAT")
        trace=[]
        for i,p in enumerate(tables):
            target=Target(columns(p))
            for key in sorted(candidates,key=lambda s:(len(s.split()),s)):
                hit=target.embedding(columns(key))
                if hit:
                    check_injection(columns(key),columns(p),*hit)
                    trace.append(dict(index=i,table=p,core=key,rows=hit[0],letters=hit[1]))
                    break
        covered={t["index"] for t in trace}
        assert eliminated<=covered
        (out/f"injections-{q}.jsonl").write_text("".join(json.dumps(x)+"\n" for x in trace))
        (out/f"remaining-{q}.txt").write_text("".join(p+"\n" for i,p in enumerate(tables) if i not in covered))
        audit[q]=dict(all=expected_count,first=old,covered=len(covered),remaining=expected_count-len(covered))
    report["four_universal"]=audit
    with original("near-coverage") as z:
        ref=json.loads(z.read("coverage.json"))
    tree_cover={}
    for q,total in ((21,17),(22,101),(23,273)):
        primary=(Path("priors")/f"primary-{q}.txt").read_text().splitlines()
        yes=set(); seen=set()
        for i in range(16):
            root=Path("parts")/f"finite-trees-{i}-{head}"
            assert (root/"head.txt").read_text().strip()==head and int((root/"trees.exit.txt").read_text())==0
            batch=json.loads((root/str(q)/"evidence/verified.json").read_bytes())
            assert [v["index"] for v in batch["rows"]]==list(range(i,total,16))
            seen.update(v["index"] for v in batch["rows"])
            yes.update(primary[v["index"]] for v in batch["rows"] if v["excluded"])
        assert seen==set(range(total)) and len(yes)==ref[str(q)]["excluded"]
        other=set()
        if q==21:
            def pattern(cols):
                return " ".join(sorted("".join(map(str,c)) for c in cols))
            original_anchors=[pattern(fixed) for fixed,_ in anchors()]
            assert set(primary)==set(original_anchors)
            other={original_anchors[i] for i in range(17) if results[f"quartet-anchor-{i}"]["status"]=="UNSAT"}
        tree_cover[q]=dict(rooted=total,integer_proofs=len(yes),cnf=len(other),
                           overlap=len(yes & other),remaining=sorted(set(primary)-yes-other))
    report["near_faces"]=tree_cover
    (out/"finite-results.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))


if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="h6-inputs":h6_inputs()
    elif mode=="query":query(int(sys.argv[2]))
    elif mode=="aggregate":aggregate(sys.argv[2])
    else:raise ValueError(mode)

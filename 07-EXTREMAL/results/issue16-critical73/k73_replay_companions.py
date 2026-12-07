"""Compare the complete candidate reduction and exact word outputs with frozen choices."""
from pathlib import Path
from hashlib import sha256
import json
import sys


area=Path(__file__).resolve().parent
results=Path('evidence')
read=lambda name:json.loads((results/(name+'.stdout')).read_bytes())
if sys.argv[1:] == ['reductions']:
    profiles=json.loads((area/'five-69-inputs.json').read_bytes())
    extras=[json.loads(line) for line in (area/'five-69-queries.jsonl').read_text().splitlines()]
    assert len(profiles['sources'])==194 and len(extras)==22
    assert sha256((area/'five-69-inputs.json').read_bytes()).hexdigest()=='1a965c8d3883e15d5ada6d9aa8e6194c5249c47b9a6c1053a319cba4f87becbc'
    assert sha256((area/'five-69-queries.jsonl').read_bytes()).hexdigest()=='a4b7cf325a9c92d829caf462318ca820718676378bca1e03df091774e135f65d'
    a,b,c,d=map(read,['arithmetic','geometry','skeletons','screen'])
    assert (a['arithmetic_profiles'],a['surviving'],b['feasible'],len(c),len(d))==(21,16,10,34,34)
    survivors=[[i,r['states']] for i,r in enumerate(d) if r['states']]
    assert survivors==[[27,4],[28,236],[31,236],[33,1651]]
    print(json.dumps(dict(bound_old_inputs=[194,22],steps=[21,16,10,34,4],survivors=survivors)))
else:
    side=int(sys.argv[2])
    assert sys.argv[1]=='words' and side in (46,47)
    gold={46:'53ac7339be1bc40be51f9ad714036efa8392ccb2030cb9e90452f9e41359366b',
          47:'eccc04c566ef94419c66eeac0cc04f8cb5b38d6284b7ae987afc2e291251ac9d'}[side]
    report=read('writer')
    pairs=read('verify')
    assert report['sha256']==gold==(results/'hash.stdout').read_text().split()[0]
    assert report['used_symbols']==report['q']==435372+side
    assert pairs['histogram']==[0,0,0,0,2628] and pairs['pairs']==2628
    assert report['n']==61348+(side==47) and report['words']==73
    print(json.dumps(dict(q=report['q'],n=report['n'],labels=report['used_symbols'],
                          pairs=pairs['pairs'],histogram=pairs['histogram'],sha256=gold)))

"""Record the individual seven- and eight-letter tests used by the q=16 and q=20 reductions."""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'issue16-three'))
from experiment import solve

targets={
    'sixteen': '244 244 344 344 444 422 422',
    'twenty': '144 244 244 344 344 444 412 421',
}

if __name__=='__main__':
    name,mode=sys.argv[1:]
    result=solve(targets[name],mode,240,Path('evidence')/(name+'-'+mode),Path('solver/bin'),Path('evidence/cuts'))
    print(name,mode,result['status'],result['exit'],result.get('proof_exit'),flush=True)
    if name=='twenty':
        assert (result['status'],result['exit'],result['proof_exit'])==('UNSAT',20,0)

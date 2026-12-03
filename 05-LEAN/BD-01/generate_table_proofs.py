"""Generate the Lean proofs for the BD-01 graph table data."""

import argparse
from pathlib import Path

from generate_tables import MODULES

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=MODULES)
opts = parser.parse_args()
MODULES = opts.output
output = MODULES / "TableProofs"
output.mkdir(parents=True, exist_ok=True)

prefix="""import BinaryDeletionFormalization.BallDP

namespace BinaryDeletion.BD01.TableProofs
open BinaryDeletion.BD01
set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 8192

"""
jobs=[]
specs=[
    ("Words","wordsFastOK",3498,32,4),
    ("Routes","routeFastOK",4096,32,4),
    ("Rows","edgesOK",3498,8,8),
    ("Owners","ownersOK",512,1,8),
]
combined={}

def fold(names):
    if len(names)==1:
        return names[0]
    mid=len(names)//2
    return f"(combine {fold(names[:mid])} {fold(names[mid:])})"

for kind, pred, bound, size, limit in specs:
    groups=[]
    for start in range(0,bound,size*limit):
        end=min(bound,start+size*limit)
        label=f"{kind}{start:04}"
        steps=[]
        names=[]
        for chunk in range(start,end,size):
            length=min(size,end-chunk)
            name=f"slice_{kind}_{chunk}"
            names.append(name)
            steps.append(f"private theorem {name} : scan ({pred} model) {length} {chunk} = true := by decide +kernel")
        text=(prefix+"\n".join(steps)+
              f"\n\ntheorem check{label} : scan ({pred} model) {end-start} {start} = true :=\n  {fold(names)}\n\n"
              "end BinaryDeletion.BD01.TableProofs\n")
        path=output/(label+".lean")
        path.write_text(text,encoding="utf-8",newline="\n")
        jobs.append(path)
        groups.append(f"check{label}")
    combined[kind]=(pred,bound,groups)
proofs="\n".join(f"import BinaryDeletionFormalization.TableProofs.{p.stem}" for p in jobs)
proofs+="\n\nnamespace BinaryDeletion.BD01.TableProofs\n"
for kind,(p,b,groups) in combined.items():
    proofs+=f"theorem verified{kind} : scan ({p} model) {b} 0 = true :=\n  {fold(groups)}\n\n"
proofs+="""
theorem modelValid : Valid model where
  words i hi := by
    rw [← wordsFastOK_eq]
    exact scan_at verifiedWords (Nat.zero_le _) (by simpa [model] using hi)
  routes i hi := by
    rw [← routeFastOK_eq]
    exact scan_at verifiedRoutes (Nat.zero_le _) (by simpa using hi)
  owners i hi := scan_at verifiedOwners (Nat.zero_le _) (by simpa using hi)
  edges i hi := scan_at verifiedRows (Nat.zero_le _) (by simpa [model] using hi)

end BinaryDeletion.BD01.TableProofs
"""
aggregate=MODULES/"BD01ModelChecked.lean"
aggregate.write_text(proofs,encoding="utf-8",newline="\n")

print(f"Generated {len(jobs)} graph validity modules and their aggregator.")

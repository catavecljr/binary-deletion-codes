"""Check each witness, rank reduction and clausal certificate receipt."""
from hashlib import sha256
import json
from pathlib import Path
import sys

out = Path(sys.argv[1])
def log(name):
    return (out / (name+".stdout")).read_bytes()

expected = {
    "high-types": "530f4fd55918289251d1fcf1bcc5af8a455bc94abedca03c3380d05075252a7b",
    "faces": "3e3d1df8ed6a2ea42e30d47784e85dd554437f8591e5d07247653b8392cc53bb",
    "skeletons": "dc46dce06a8738d8804c013c5b81b4020eab520ec4dcd13b4cfa9fbe96bfc2ee",
}
for label, digest in expected.items():
    assert sha256(log(label).replace(b"\r\n",b"\n")).hexdigest() == digest
words = {}
for side, digest in [(51, "cdd44141ca07c45121b7f7efb1b528d925fbc3763a3fce2a69429c65c88b6694"),
                     (52, "b075becf8d452dec9d6058e6dd1160274affde6dfecab3639f45d42ec539f10a")]:
    q, n = 597240+side, 75844+int(side==52)
    result = json.loads(log(f"check-{side}"))
    assert result == dict(k=81, q=q, n=n, pairs=3240, histogram=[0,0,0,0,3240])
    assert log(f"hash-{side}").decode().split()[0] == digest
    words[q] = dict(n=n, pairs=3240, sha256=digest)
parsed = json.loads(log("parse"))
assert (parsed["variables"], parsed["clauses"]) == (20547,233126)
assert int((out/"solve.exit.txt").read_text()) == 20
assert int((out/"proof.exit.txt").read_text()) == 0 and b"s VERIFIED" in log("proof")
print(json.dumps(dict(head=(out/"head.txt").read_text().strip(),words=words,
                      cnf=parsed["sha256"], solver_exit=20, proof_exit=0, uniform_from=597292)))

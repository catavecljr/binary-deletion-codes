"""Read the archived vectors, apply the T1 degree test directly, and verify their receipts."""
from hashlib import sha256
from pathlib import Path
import json


def main():
    directory = Path(__file__).resolve().parent
    for suite in ("cores", "binary"):
        path = directory / suite
        receipt = json.loads((path / "receipt.json").read_bytes())
        for step in receipt["steps"]:
            if step["exit"] != 0:
                raise ValueError(step["argv"])
            for name, digest in step["sha256"].items():
                if sha256((path / name).read_bytes()).hexdigest() != digest:
                    raise ValueError(name)
        print(f"{suite}: {len(receipt['steps'])} exits and raw stream hashes verified at {receipt['tested_sha']}")

    vectors = []
    for e in range(9):
        record = json.loads((directory / "cores" / f"e{e}.json").read_bytes())
        if record["e"] != e:
            raise ValueError(e)
        vectors.extend((e, row["lengths"]) for row in record["vectors"])
    for q in range(3, 29):
        # Multiplicity <=2 gives the absolute cap 2q.
        for n in range(2 * q, 2, -1):
            for e, lengths in vectors:
                if e > q:
                    continue
                need = [max(0, (n - a + 1) // 2) for a in lengths]
                if max(need) <= q - e and sum(need) <= 2 * (q - e):
                    break
            else:
                continue
            break
        else:
            raise ValueError(f"no feasible length at q={q}")
        if n != (4 * q + 4) // 3:
            raise ValueError((q, n))
        print(f"q={q} N={n} e={e} lengths={lengths} demands={need}")


if __name__ == "__main__":
    main()

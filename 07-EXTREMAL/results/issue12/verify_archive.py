"""Check the identities, numeric exits and exact stream bytes in the saved receipts."""
import hashlib
import json
from pathlib import Path


def check_archive(root):
    receipts = sorted(root.glob("issue12-*/receipt.json"))
    if not receipts:
        raise ValueError(f"No run receipts under {root}")
    for path in receipts:
        record = json.loads(path.read_bytes())
        if path.parent.name != f"issue12-{record['suite']}-{record['sha']}":
            raise ValueError(f"Wrong checkout or suite in {path}")
        files = dict(record.get("certificates_sha256", {}))
        for step in record["steps"]:
            if step["exit"] != 0 or not step["argv"]:
                raise ValueError(f"Failed or unidentified command in {path}")
            files.update(step["sha256"])
        for name, expected in files.items():
            data = (path.parent / name).read_bytes()
            if hashlib.sha256(data).hexdigest() != expected:
                raise ValueError(f"Digest mismatch in {path.parent / name}")
        print(path.parent.name, "steps", len(record["steps"]), "verified hashes", len(files))


if __name__ == "__main__":
    check_archive(Path(__file__).resolve().parent / "evidence")

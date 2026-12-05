"""Wait for the original run's verified shards without depending on its graph job."""
import json
import os
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

repo = os.environ["GITHUB_REPOSITORY"]
run = os.environ["SOURCE_RUN"]
source_head = os.environ["PROOF_HEAD"]
base = f"https://api.github.com/repos/{repo}/actions/runs/{run}"
headers = {"Authorization": f"Bearer {os.environ['GH_TOKEN']}",
           "Accept": "application/vnd.github+json", "User-Agent": "bd01-recovery"}
expected = set(range(96))


def read(url):
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


while True:
    try:
        summary = read(base)
        if summary["head_sha"] != source_head:
            raise ValueError("original proof run has the wrong commit")
        shards = {}
        for page in (1, 2):
            for job in read(f"{base}/jobs?per_page=100&page={page}")["jobs"]:
                match = re.fullmatch(r"replay \((\d+)\)", job["name"])
                if match:
                    shards[int(match[1])] = job
        passed = {i for i, j in shards.items() if j["conclusion"] == "success"}
        failed = {i: j["conclusion"] for i, j in shards.items()
                  if j["status"] == "completed" and j["conclusion"] != "success"}
        print(f"{len(passed)}/{len(expected)} proof shards passed; other jobs are independent", flush=True)
        if failed or (summary["status"] == "completed" and passed != expected):
            raise SystemExit(f"original replay needs attention: {failed}; unfinished {sorted(expected-passed)}")
        if passed == expected:
            break
    except HTTPError as error:
        if error.code not in (429, 500, 502, 503, 504):
            raise
        print(f"retrying GitHub HTTP {error.code}", flush=True)
    except (URLError, TimeoutError) as error:
        print(f"retrying GitHub request: {error}", flush=True)
    sleep(150)

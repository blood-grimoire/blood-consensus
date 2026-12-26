#!/usr/bin/env python3
"""Independent cross-check for Blood Consensus.

validators is an admin method, and the public nodes refuse it.
This cross-check proves both halves of the spell:

- the success render, against the court's Blood Mock serving a
  fixture built to the documented rippled shape. The fixture is
  hand-built and is named as such wherever it appears: no
  public node serves this method, so no recorded fixture can
  exist;
- the live refusal, against the real public nodes. The spell
  must render node_refused, and this script's own curl control
  must show the same refusal from the node's side — an HTTP 403
  with the body Forbidden. The script also probes
  validator_list_sites and the Clio server for the record, and
  prints what they answer; those probes inform the chapter and
  gate nothing.

Usage: python3 consensus.py check
Every line must read AGREE.
"""

import json
import os
import subprocess
import sys
import time
import urllib.request
import urllib.error

for _k in list(os.environ):
    if "proxy" in _k.lower():
        del os.environ[_k]
os.environ["NO_PROXY"] = "*"

HERE = os.path.dirname(os.path.abspath(__file__))
MOCK = os.path.join(HERE, "..", "blood-mock", "blood_mock")
SPELL = os.path.join(HERE, "blood_consensus")
PORT = 8921
ALTNET = "http://s.altnet.rippletest.net:51234/"
CLIO = "http://clio.altnet.rippletest.net:51233/"


def consensus_lines(result):
    out = []
    for v in result["validators"]:
        out.append(f"CONSENSUS validator={v['validation_public_key']} "
                   f"trusted={str(v['trusted']).lower()}")
    out.append(f"CONSENSUS_TOTAL validators={len(result['validators'])} "
               f"trusted_keys={len(result.get('trusted_validator_keys', []))}")
    return out


def raw_post(url, body_obj):
    req = urllib.request.Request(url, data=json.dumps(body_obj).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def run_spell(args):
    return subprocess.run([SPELL] + args, capture_output=True, text=True, timeout=60)


def report(name, ok, detail=""):
    print(f"{'AGREE' if ok else 'DISAGREE'} {name}")
    if not ok and detail:
        print(f"  {detail}")
    return ok


def main():
    if len(sys.argv) != 2 or sys.argv[1] != "check":
        print("usage: python3 consensus.py check")
        return 2
    results = []
    fixture = json.load(open(os.path.join(HERE, "fixtures", "handbuilt-validators.json")))
    want = consensus_lines(fixture["result"])

    server = subprocess.Popen([MOCK, os.path.join(HERE, "fixtures", "mock-validators.json"), str(PORT)],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        line = server.stdout.readline().strip()
        assert line == f"MOCK listening on 127.0.0.1:{PORT} fixtures=1", line
        time.sleep(0.2)
        lab_url = f"http://127.0.0.1:{PORT}/"
        proc = run_spell(["fixtures/policy-lab.txt", lab_url])
        lines = proc.stdout.splitlines()
        ok = proc.returncode == 0 and lines[:-1] == want
        results.append(report("lab hand-built validators shape", ok, f"stdout={proc.stdout!r}"))
        proc = run_spell(["fixtures/policy-deny.txt", lab_url])
        results.append(report("deny before wire",
                              proc.stdout == f"DENY rule=cleartext_http url={lab_url}\n"
                              and proc.returncode == 1,
                              f"exit={proc.returncode} stdout={proc.stdout!r}"))
    finally:
        server.kill()

    proc = run_spell(["fixtures/policy-testnet.txt"])
    ok = (proc.returncode == 1
          and proc.stdout == f"CONSENSUS_ERROR error=node_refused node={ALTNET}\n")
    results.append(report("live testnet refusal rendered", ok,
                          f"exit={proc.returncode} stdout={proc.stdout!r}"))

    code, body = raw_post(ALTNET, {"method": "validators", "params": [{}]})
    ok = code == 403 and body.strip() == "Forbidden"
    results.append(report("control sees the same refusal", ok,
                          f"code={code} body={body.strip()!r}"))

    for url, method in ((CLIO, "validators"),
                        (ALTNET, "validator_list_sites"),
                        (CLIO, "validator_list_sites")):
        code, body = raw_post(url, {"method": method, "params": [{}]})
        print(f"EVIDENCE {method} at {url} -> HTTP {code}, "
              f"body begins {body.strip()[:60]!r}")

    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())

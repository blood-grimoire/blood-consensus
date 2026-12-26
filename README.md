<p align="center"><img src="assets/logo.png" alt="Blood Consensus" width="280"></p>

# Blood Consensus

**Status:** ✅ CAST — built and verified 2026-12-25
**Stance:** Open — Local. **Capabilities:** the first-party `pkg/http` package's declared set (`Clock`, `Fs`, `Net`, `Process`, `Random`, `Scheduler`) plus this spell's own `Fs` read of the policy file, the `Clock`, and `Stdio`.
**Writing:** the Ledger writing, cast on the Communion chain. Consensus speaks to COM-03, COM-06, COM-07, and COM-11. No COM gate is marked passed by this chapter; the battery stands 0/12.

The spell asks a node for its validator view (validators) and returns it in a normalized shape with provenance, where the node supports the call. The public nodes do not, and this chapter carries that finding in the open. The spell speaks exactly one method, `validators`. **The spell never signs. The spell never submits.** No code path in this spell builds a transaction.

## Protocol

```
$ blood_consensus fixtures/policy-testnet.txt
CONSENSUS_ERROR error=node_refused node=http://s.altnet.rippletest.net:51234/
```

The full verdict set and the failure modes stand in [SPELL.md](SPELL.md) and in the source header of `main.blood`.

## Proof tier

The live evidence is a **faithfully rendered refusal**: validators is an admin method, the public nodes refuse it at the HTTP layer, and the cross-check's own curl control shows the same refusal (HTTP 403, body Forbidden) from the node's side. The success render stands proven against a fixture built to the documented rippled shape, served by Blood Mock, and labeled hand-built wherever it appears. The cross-check also probes the Clio server and validator_list_sites for the record: Clio answers validators with a JSON unknownCmd error, and validator_list_sites earns the same 403 on the rippled node.

## Caller

`consensus.py` is the independent cross-check. It ports the render to Python and runs the Blood binary against the lab double and against the live testnet node with a non-Blood control.

- `python3 consensus.py check` — every line must read AGREE

## Receipts (2026-12-25)

- `blood check` ok · `blood lint` 0 findings · `blood test` **2 of 2**
- Binary: `blood_consensus`, 1,806,624 bytes, native ELF
- Lab run: Blood Mock served the hand-built fixture (two validators in the documented shape) and the spell rendered it whole
- Live run: the spell asked the live public node and rendered its refusal as node_refused; the cross-check's curl control received the same HTTP 403 Forbidden from the same node in the same run
- Cross-check: `consensus.py check` — **AGREE** on all 4 cases plus 3 evidence probes

## The law

Blood is an early pre-alpha language. Nothing in this org touches keys, payments, or production systems. Every spell declares its reach in its own source, and the compiler enforces the declaration. A manifest describes intent. Only the compiler, the execution environment, and independent tests enforce it.

*Agents bound by Blood.*

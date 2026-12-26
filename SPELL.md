# Blood Consensus — the spell

**Status:** Cast

## Purpose

The spell asks a node for its validator view (validators) and returns it in a normalized shape with provenance, where the node supports the call. The public nodes do not, and this chapter carries that finding in the open. The spell speaks exactly one method: `validators`. The methods change nothing on any ledger. The spell stands on the Communion chain: Blood Gate's policy judges the node, the policy configures the transport, and `pkg/http` carries the read that rides POST.

## The law of this spell

Consensus never signs. Consensus never submits. The spell holds no keys. The spell's requests are reads, and reads are all the spell can express: no code path in this spell builds a transaction, a signature, or a submission.

## Stance

- **Stance:** Open — Local.
- **Declared capabilities:** the first-party `pkg/http` package declares Clock, Fs, Net, Process, Random, and Scheduler. This spell's own source adds an Fs read of the policy file, the Clock for the witness line, and Stdio. The declared set is wide because the package's set is wide. The fact is reported, not hidden.
- **Enforced restriction:** three mechanisms bind this spell, and each is named. The Gate judgement runs before the request is built, and a DENY ends the run with no wire contact. The parsed policy becomes the `ClientFetchConfig`, so judge and client read the same document in the same run. The response limit is enforced by `pkg/http` while the body arrives.
- **Stated plainly:** the spell reads only the policy file named in its first argument and queries only the node the policy admits. Those are disciplines of this spell's code. The capability grant itself is the wide one above, and no narrower grant is claimed.

## Protocol

Usage: `blood_consensus <policy-file> [node-url]`. The node defaults to `http://s.altnet.rippletest.net:51234/`, a public XRPL testnet node in its plain-HTTP form. The verdict set stands in the source header of `main.blood`, and the protocol block in README.md shows a real run.

- Exit 0 on a rendered result.
- Exit 1 on a Gate denial, a node error, or a transport failure.
- Exit 2 on a shape, policy, or usage error, before any wire contact.

## The rendering

- The public nodes refuse this admin method with a plain-text body, not a JSON envelope. The spell renders a non-JSON answer from this method as node_refused. A JSON error envelope renders in the node's own word, as Clio's unknownCmd does.
- The documented response shape carries no ledger reference, so the witness ledger_index is 0 and validated is false on the success path. The spell reports what the method gives, and the method gives no ledger.
- The spell is cast for the node an operator runs. Its live evidence on public infrastructure is the refusal, and this chapter does not dress the refusal as anything else.

## Limits

One node, one read per run. The response limit is 262144 bytes at the wire. The request timeout is 20 seconds. Plain HTTP only: `pkg/tls` stays unaudited and unused.

## Failure modes

- A denied node earns no wire contact.
- A malformed argument earns no wire contact and no policy judgement.
- A node error renders in the node's own word. The spell never invents a friendlier one.
- An undecodable reply earns `bad_response`. The spell never renders a partial result as if it were whole.

## Proof tier

The live evidence is a **faithfully rendered refusal**: validators is an admin method, the public nodes refuse it at the HTTP layer, and the cross-check's own curl control shows the same refusal (HTTP 403, body Forbidden) from the node's side. The success render stands proven against a fixture built to the documented rippled shape, served by Blood Mock, and labeled hand-built wherever it appears. The cross-check also probes the Clio server and validator_list_sites for the record: Clio answers validators with a JSON unknownCmd error, and validator_list_sites earns the same 403 on the rippled node.

## Communion battery

This spell speaks to COM-03 (destination policy), COM-06 (resource limits), COM-07 (response validation), and COM-11 (execution evidence). This chapter marks no COM gate passed. The battery stands 0/12 until a dedicated qualification run.

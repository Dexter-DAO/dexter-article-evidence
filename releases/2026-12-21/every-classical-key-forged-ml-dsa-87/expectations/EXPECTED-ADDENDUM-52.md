# Expectations addendum 52: the read rule, made true as built

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's ruling after research's reviewer read `fa6aa662`. It states no new figure and changes no outcome or refusal row. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.**

Research's reviewer found two places where the driver at `fa6aa662` did not do what addendum 46 says.

**(a) A JSON-RPC error answer outside the transport's four transient codes was raised at once,** with no retry and no second host (`harness_a_reads.py` at `fa6aa662`, `PatientRpc.call`; `public_rpc_transport.py:66`, `:198-201`).

**(b) `blockhash()` stopped the run if no new finalized blockhash came within 16 s** (`public_rpc_transport.py:412-420`).

## The rule now, as built

- **Every RPC call is retried across all hosts in turn**, with backoff, for up to 10 minutes, whatever made it fail: a transport failure, an HTTP error, or any JSON-RPC error answer, transient or not (`harness_a_reads.PatientRpc.call`). Each retry is logged by host, with its code.
- **A new finalized blockhash is waited for up to 10 minutes** (`harness_a_reads.PatientHarness.blockhash`). It asks the next host every 50 tries and logs every 25.

**Exempt: an answer that IS the outcome of a step.** These are raised at once, with no second try and no other host:
- `sendTransaction` answered with code -32002: the node's own simulation refused the transaction before sending it, so nothing was sent. For "blockhash not found" the send path re-signs only after the old signature is dead everywhere (addendum 46, section 3). Every other -32002 is the step's refusal, and the step is judged by it.
- `simulateTransaction` answered with code -32002, for the same reason.

The driver's own simulation of an expected refusal (sent with preflight skipped) gets its verdict as an ordinary answer, with the error in its value. That answer is the step's outcome by nature: it is judged, never retried.

**Why only these.** A refused simulation or a refused send is the chain's answer about the step itself. Asking another host would ask the same question of the same chain, and retrying it for 10 minutes would hide a refusal behind a delay. Every other error answer is a statement about a host or a read, not about a step, so it falls under the 10-minute rule.

Addendum 46's Effect sentence, "A stop before the last step is left only for an outage of every host lasting more than 10 minutes, or for a refused outcome", is now true as built. A refused outcome is a step's own refusal: the exempt answers above, or a refused step judged from its landing. Research's two cases now delay the run and do not end it: error answers outside the transport's four codes, from one host or from all of them for less than 10 minutes, and a finalized blockhash that stalls for less than 10 minutes.

## Tests

`test_reads.py` adds:
- a host answering a read with the non-transient JSON-RPC code -32601, followed by the other host answering it: the read succeeds, and the retry is logged with its code;
- a host answering `sendTransaction` with -32002: raised at once, with no second host;
- 25 s of a node serving the same finalized blockhash, then a new one: waited out, not a stop.

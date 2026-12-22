# Expectations addendum 46: the read rule

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings of Dec 16, 11:40 PM ET. It states no new figure and changes no outcome or refusal row. Nothing pushed is edited. It extends addendum 42's rule to every figure read before the run's last step, and it replaces addendum 43's idle reader. **Every sentence below that could be lifted into public text is Branch's to word.**

**Why.** The five-hour local pass of Dec 16 (`rehearsal/20261216T173358Z`) stopped at 5.6a with nothing wrong. Account 5's "matured" figures were computed mid-run by a strict read of a block the node had already purged. The idle reader read nothing in five hours and logged nothing. On devnet the same mid-run read would stop a clean attempt if one host failed for about 30 s.

## 1. Figure reads never stop the run before its last step

- **One cache, fed at landing.** Every figure that rests on a block's parent time reads it from one cache. Its sources are:
  - each filing, meaning a landed transaction that carries a `ProtectedActionProposed` event: every clock-rule filing, the spans' filings and limit requests among them;
  - each held party's lock.

  Each source is read ONCE when it lands, best effort: one try, every call bounded at 4 s, no retries. A read that fails is queued.
- **The idle reader** (replacing addendum 43's):
  - It works through the queue in the scheduler's idle moments, only when a read can end 15 s before the next scheduled send.
  - Each attempt is logged, with its outcome or its reason, and with a running count of reads tried, read and failed.
  - An entry that fails moves to the back of the queue, so it can never block the entries behind it.
- **After the last step,** whatever is still queued is read strictly (retried for about 30 s over the RPC of section 3). A read that still fails is **NOT READ, by name**, exactly as addendum 42 states. It is never filled from block time + W, and `run.py read-clock` reads it afterwards.
- **Account 5's and 5b's spans** read only the cache. They are computed again after the last step. A span whose parent time is still not read is NOT READ, by name, and `read-clock` can read it later.
- The margins (`held_timing`) read the cache first, as before.
- **The clock rule's decision in setup** is no longer a strict read. The first filing whose clock record decides it sets the CLOCK RULE line; an undecided or unread one leaves the rule open for the next filing. The validator pass's stop when a program reads its own block's time is unchanged.
- **Record-only reads** never stop the run either: the snapshots of an Account's records, the balances recorded beside each step, the parties' results, K3's limit reads, 11.5b-twin's balances, Account 9's custody reads, and the closer's balances. Each is bounded: two tries a host, 8 s a request, 30 s in all. A failure is recorded NOT READ, by name, in the summary's `not_read` list and in the attempt's line as `records_not_read`. It is no stated figure, so it does not count among the figures "not yet read". A party's result whose read failed is read again after the last step.
- `not_party_log` (11.5b) reads the logs from its own landing's journal row, which `settle` already read back. It makes no second read.

## 2. A due time a later step waits for comes from the landing itself

A ticket's `ready_at` and a recovery's `ready_at` are taken from the `ProtectedActionProposed` and `OwnerRecoveryStarted` events of the transaction that created them. `settle` already reads that transaction back (`getTransaction`), so no second read is made. The chain is read only for a landing this process did not see, such as a resumed run's earlier step, and the log says so. A filing's due time for the margins comes from the same event.

## 3. Every other read a later step depends on, and the send and confirm path

- **Every RPC call is retried across all hosts in turn** (`harness_a_reads.PatientRpc`). Each host keeps the transport's own retries for 429s, 5xx answers, timeouts and the transient JSON-RPC codes, three tries before the next host is asked.
  - The backoff grows with each full turn of the hosts, to at most 30 s.
  - A call stops the run only after every host has failed it for **10 minutes**.
  - A JSON-RPC answer, such as a refused simulation, is an answer and is raised as it is.
  - Every retry is logged by host, never by URL, with a running count.
- **A step never lands twice.** Before any re-sign with a new blockhash:
  1. the old blockhash is let expire;
  2. the old signature's status is read on every host.

  A signature found landed is settled, never sent again. This applies when a blockhash expires before landing, when a node's preflight cannot see the blockhash, and when a resumed run finds a pending step.
- A send may be re-signed for up to 10 minutes (at least three blockhash lifetimes). Reading back a landed transaction (`getTransaction`) waits up to 10 minutes for a node that has not yet indexed it, asking the next host every 20 tries.

**Effect.** A 30-second outage of one host, or several minutes of 429s, delays the run but never ends it. A stop before the last step is left only for an outage of every host lasting more than 10 minutes, or for a refused outcome. A delay can push a timing figure past its stated bound. Under addendum 43 that run is recorded "reached its last step with N stated figure(s) off", named with stated against measured.

## 4. Tests

- `test_reads.py` runs the real urllib path of the bounded reads through a JSON-RPC stub server on 127.0.0.1. The stub answers a few read methods; it is not a validator and runs no program. It shows:
  - the idle reader reading queued sources into the cache, logging each attempt and moving a failing entry to the back;
  - a landing read, and a failed landing read that is queued and never raises;
  - one host failing for 45 s with a second host: every call is answered;
  - one host failing for 45 s with no second host: the call is retried until the host answers;
  - every host failing for 700 s: the only stop;
  - the old signature's status read on every host before a re-sign;
  - a failed record-only read recorded NOT READ by name.
- `test_clock_not_read.py` is updated to the new reader. Addendum 42's checks are unchanged.

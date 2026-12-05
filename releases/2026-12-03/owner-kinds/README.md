# An Account's owner changes to a different kind of key

An Account's owner can replace its key with a different kind of key. The Account keeps its address. Its money, its open orders, its credit line and its books stay exactly where they are, and the key it replaced can no longer act.

The earlier records showed an owner replacing one key with another of the same kind, and an Account restored under a new key by its guardians ([both sides](../../2026-11-18/both-sides/README.md), [recovery](../../2026-11-06/recovery/README.md)). This record shows the kind of key itself changing.

## What ran

Three changes of kind ran on the compiled Account programs:

- A signing key replaced by a P-256 key held by software.
- A signing key replaced by a passkey.
- A passkey replaced by a signing key.

In each one:

- **The address did not change.** The Account's record sits at the same address before and after, and every byte of its identity is unchanged. Only the owner field and the Account's generation number moved.
- **Nothing else moved.** Across the change to a P-256 key, 64 other accounts were read back byte for byte identical, among them 15 token accounts, the Account's credit line, its permission and budget, its books and its lender facility. Across a change to a passkey on an Account with two open orders, 106 accounts were identical, including both orders and the money held for them.
- **Commitments stayed in force.** Two orders were accepted while the owner held a signing key. After the owner became a passkey, the new owner's attempt to withdraw the money held for those orders was refused (`FundingCashShortfall` 6033), its withdrawal of free cash was accepted, and a bill on the first order was admitted. The seller was later paid on both orders.
- **The earlier key stopped at once.** The first key tried to take the Account back and was refused (`OwnerAuthority` 6001). Proofs from an earlier owner were refused (`PasskeyGeneration` 6047).
- **The new owner acted with one proof.** Its first act, creating an operator, carried one P-256 signature in one case and one passkey assertion in the other, and nothing from the earlier key.

The change itself carries two things: the current owner's approval and proof that the new key is held.

## The kinds of key

The programs accept three kinds of owner: a passkey, a P-256 key, and a program that signs for an address. A plain signing key is accepted in this build for testing and transition. The owner record names its kind, and the same check serves every kind, so a further kind is an addition to that check and not a new Account: an Account moves to it the way these three changes ran, with its address, money and commitments in place. No post-quantum kind is built.

## Counts

Two traces. The first holds the changes to a P-256 key and to a passkey: 75 transactions, 6 refused, 88 recorded checks. The second holds the Account with open orders and the change back to a signing key: 165 transactions, 43 refused, 459 recorded checks. All passed. `case-index.json` names every transaction with its outcome.

## Environment and source

- Local execution in LiteSVM with a test token.
- Dexter Account commit `5d479733`; the full hash and the program hashes are in `provenance.json`.
- The suites were run again from a clean copy and reproduced both traces.

## Check it

```sh
sha256sum -c SHA256SUMS
python3 check_owner_kinds.py .
```

`check_owner_kinds.py` uses only Python's standard library. It reads the recorded account bytes around each change, confirms the address and identity bytes are the same, lists every account that stayed identical, and exits with an error if any fact on this page differs.

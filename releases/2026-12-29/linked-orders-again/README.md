# A Supply Chain Backed With Less Capital, on the Programs of December 29, 2026

Six orders make up a three-level supply chain behind one sale of 1,000,000. Backed one by one, they need 2,050,000 of a lender's money. Linked to the sale that pays for them, they need 1,300,000. The [December 3 record](../../2026-12-03/linked-orders/README.md) showed this. Here the same chain runs again on the programs that are on Solana devnet since December 29, and every step comes out the same.

- With 1,299,999 in the lender's wallet the last order is refused. With 1,300,000 it is admitted.
- With all six admitted, the lender asks for one unit of the 1,300,000 back and is refused.
- Both hold without a fee, and with a fee and interest.

## Check It Yourself

```bash
python3 check_admission.py
```

It needs Python's standard library and nothing else. It works every figure out from the bytes the traces recorded: the size of each order, the cash in the wallet before it, the program's error, and that a refusal changed no account.

| Program | SHA-256 |
| --- | --- |
| PrincipalRegistry | `a3c5752fcaac380df1c8bc187fafa6d047d02ac81c525efff6661115433cdab9` |
| ClaimsCore | `1fe0537030c4e2c42a44c3bd65cd4f877f78ff65f7a438d0c513cd73326cd055` |
| PoolIssuer | `8c31f0faea0bda979243b19a7e780727937968976bca40a54d3adf5f1176a53a` |

## Limits

- The chain ran in the test suites' own in-process copy of Solana, on the compiled programs. It has not run on devnet.
- It covers the six orders being admitted and refused. The December 3 record has the first payments through the chain, and its two models follow a linked chain to the end.
- Each trace is the run's own, with this machine's folder names taken out. That changes a file's fingerprint, so both are given:

| Trace, unpacked | As published | As the run wrote it |
| --- | --- | --- |
| No fee | `3af2ff624026d0ed8e63359526530e3dcf2bbb6f3e2b7954014091f6c053680b` | `7711c40ba93cba6b99e36e74ed4f034585314437fe90c6a1fa268dcb46bb044f` |
| Fee and interest | `8bde350b72e722f4abda6a5710dd0a19ca306db64daff8966bca0d2165af1ebd` | `ebab63ca0fbb7b5a2166e5706241be17bc19e8a7375e94a19be6fb189d69218b` |

# Expectations addendum 17: the old route's count, and N6's words

HARNESS A, Wed Dec 9, 2026. Written before the local run on the frozen build reaches these steps, and before any devnet transaction. It is committed, pushed, and counted in the opening memo's digest with addenda 1 to 16. It applies to the files at `00bc812b`, none of which is changed. It follows MAIN COORDINATOR's reviewer's last read of the frozen programs (Z-1, Z-2). No outcome changes.

## 1. Z-1: on the key-held route, a seller funding its own correction is counted once

On the frozen build, G1's "the old route is byte for byte what it was" is not exact. A seller funding its own correction on the key-held route is now counted once, in the seller's slot, and the correction's funding Protector accounts must be absent. In 11.10a (the old route shown once for 1.000000, then swept), any correction the step sends on the key-held route is built that way, so that if it is refused, it is refused for the reason the step tests and not for an account layout. The step's outcome stands, as addendum 5 wrote it:
- S1's withdrawal of 1.000000 to its former native key's token account, cleared by S1's guardians: lands;
- the forger's sweep of it with a plain token transfer: lands;
- the unit never reaches the correction.

## 2. Z-2: N6's line, in these words

Addendum 12's line under each of the four orders (Account 1's 4,000 run, Account 4's 4,000, Account 5's 6,000 and Account 6's 6,000) now reads:

> "A refund is left owed: owed in the books; this build cannot pay it out. So this order cannot close. No money moved. Paying or escrowing an owed refund so the order can close is on the main build's list."

11.10c is unchanged: the close is attempted, and it is refused, or if the program treats it as a no-op, the order is shown still open.

# The two models of the linked-orders rule

The rule says how much a lender's wallet must hold for a set of linked orders. Two models check that the amount is enough on every path the orders can take. Both are plain Python with no dependencies.

## The first model

`model/linked_model.py` is the rule and every step that can move money. `model/check_linked.py` explores it. `model/CHECK-OUTPUT.txt` is the saved output of its full run: fourteen chain shapes in three settings, 2,929,551 states and 17,050,983 transitions in exhaustive runs, 25,200 random sequences of 1,302,561 events, and no state in which a wallet was short.

To run the eleven jobs that cover this release's chain, about 17 minutes on one processor:

```sh
cd model && python3 -B rerun_model.py
```

It prints one line per job and ends with:

```
RESULT: 11 of 11 jobs as expected; no wallet short on any explored state
```

The first eight jobs are the chain of this record, reserve 1,300,000, with the most that leaves the wallet reaching 1,300,000 in the exhaustive runs. The last three are the next step, where a supplier's delivery also counts as earned on the order above it: reserve 1,000,000, or 1,000,600 with fee and interest.

## The second model

`independent-model/model_final.py` was written from the rule's written description without the first model's code. `independent-model/oracle_final.py` is its worst-case search: it uses none of the rule's own quantities, plays only the steps that move money, and takes the most that can leave a wallet.

About 200 seconds on one processor:

```sh
cd independent-model && python3 -B tightness_test_chain.py > out.txt && cmp out.txt expected-output.txt
```

Its output, which `expected-output.txt` holds, gives for this chain a reserve of 1,300,000 and a worst case of 1,300,000 in all three settings, against 2,050,000 with separate orders; and for two lenders 1,000,000 and 300,000.

## Step names in the models

The models name each step with a short code:

- T0: opening a link: the business's owner marks its income order "held in the paying wallet".
- T1: accepting an income order (an ordinary order).
- T2: admitting a purchase under a link.
- T3: a seller earns.
- T4: collecting an ordinary order or a supplier's purchase.
- T5: collecting a link's income order: what its purchases can still owe stays in the wallet.
- T6: apply: withheld money pays down a purchase's debt.
- T7: unearned ceiling released or lapsing.
- T8: a correction that cuts an order, or a repayment undone.
- T9: default and write-off.
- T10: the business repays from other money.
- T11: withheld money released to the business.
- T12: refresh: anyone walks from an order to the top and frees what is no longer needed.
- T13: detach and close.
- T14: sale of a loan.
- T15: apply from the business's receiving account.

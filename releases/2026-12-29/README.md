# December 29, 2026

[An Order and Two Running Bills on Dexter Account](order-and-running-bills/README.md): 174 transactions on public Solana devnet. An agent's order is accepted only with the owner's permission, the money and the seller's acceptance together. When the owner stops the agent, the seller can still bill what it had billed plus the small amount both sides agreed on, for a short time, and not one unit more.

[A Supply Chain Backed With Less Capital, on the Programs of December 29, 2026](linked-orders-again/README.md): six linked orders admitted with 1,300,000 behind them and refused with one unit less; backed one by one they need 2,050,000. The compiled programs, in the test suites' own copy of Solana.

Earlier records of the same claims: [November 19, devnet](../2026-11-19/devnet/README.md), [November 18, local](../2026-11-18/README.md), [December 3, linked orders](../2026-12-03/linked-orders/README.md).

```bash
cd order-and-running-bills && python3 verify_order_and_bills.py --rpc
```

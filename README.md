<p align="center">
  <img src="https://raw.githubusercontent.com/Dexter-DAO/dexter-x402-sdk/main/assets/dexter-wordmark.svg" alt="Dexter" width="240">
</p>

# Dexter — Research & Evidence

**A new architecture for economic activity.**

Dexter Labs Corporation is building a financial network around principal-centric accounting: an architecture that organizes capital, economic authority, commitments and earned claims around the economic principal rather than the institution administering its account.

This repository contains the execution records, program source and reproducible tests behind that architecture.

[Company reference](https://dexter.cash/llms.txt) · [Research evidence index](research-index.json) · [Verification](#check-them-yourself)

## What the records show

### Independently assembled productive enterprises

Fourteen independent principals formed a three-level production and financing chain. Each level had its own lender, authority and settlement. Every supplier was paid without waiting for payment from the level above.

[Enterprise record and reader's guide](releases/2026-12-01/README.md)

### Seller payment without borrower credit risk

A lender takes the risk that a borrower does not repay and is paid interest for it; the seller takes none. The seller collected its full payment even after both debtors stopped repaying and the lender switched its facility off.

[Non-payment record](releases/2026-12-01/non-payment/README.md)

### Account foundations

Permission is separate from possession. The owner's permission, the money behind an order, and the seller and agreed terms meet in one transaction. Earned payment collects without a new signature from the buyer, agent, lender or Dexter; obligations survive changes in authority.

## Explore the evidence

- **Capital ownership and backing:** [Yield-bearing capital](releases/2026-11-17/README.md), [shared reserves](releases/2026-11-18/shared-reserve/README.md), [seller-backed refunds](releases/2026-11-18/refund-promise/README.md).
- **Commercial commitments and settlement:** [Commitment](releases/2026-11-18/README.md), [delivery rules](releases/2026-11-18/delivery-rules/README.md), [early settlement](releases/2026-11-18/early-settlement/README.md), [receipt book](releases/2026-11-19/tab-receipt-book/README.md).
- **Independent authority and continuity:** [Permission rules](releases/2026-11-18/permission-rules/README.md), [revocation](releases/2026-11-18/revocation/README.md), [recovery](releases/2026-11-06/recovery/README.md).
- **Public-network verification:** [Mainnet payment record](excerpts/records.md#the-oct-30-mainnet-record), [November 19 devnet run](releases/2026-11-19/devnet/README.md).

## Evidence library

[December 1](releases/2026-12-01/README.md) — enterprise composition and non-payment  
[November 19](releases/2026-11-19/README.md) — settlement, replay protection, devnet and source  
[November 18](releases/2026-11-18/README.md) — commitments, delivery, backing and authority  
[November 17](releases/2026-11-17/README.md) — July mainnet earning run  
[November 6](releases/2026-11-06/README.md) — billing, recovery and API purchase

The [research index](research-index.json) connects all 23 recorded results and 29 evidence collections to their environments and supporting records. The December 1 experiments ran locally against the November 19 Account build; earlier records include Solana devnet and mainnet executions.

## Articles

[**Turns Out the Impasse Was a Tech Problem**](https://x.com/BranchManager69/status/2123118207779143791) — [Article evidence](articles/the-account-inversion/README.md) · [Article catalog](articles/index.json) · [November 19 package](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-11-19/dexter-article-evidence-2026-11-19.zip)

## Check them yourself

[Claims and falsification criteria](releases/2026-12-01/CLAIMS.md) · [Reproduction harness](releases/2026-12-01/harness/README.md) · [Program source](releases/2026-11-19/source/README.md) · [Negative tests](releases/2026-11-18/README.md#the-commit)

```sh
git clone https://github.com/Dexter-DAO/dexter-article-evidence.git
```

[December 1 evidence ZIP](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/dexter-article-evidence-2026-12-01.zip) · [SHA-256 checksum](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/SHA256SUMS)

---

[Dexter](https://dexter.cash) · [Documentation](https://docs.dexter.cash) · [Dexter-DAO](https://github.com/Dexter-DAO)

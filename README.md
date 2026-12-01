<p align="center">
  <img src="https://raw.githubusercontent.com/Dexter-DAO/dexter-x402-sdk/main/assets/dexter-wordmark.svg" alt="Dexter" width="240">
</p>

<a id="dexter--research--evidence"></a>

# Dexter research and evidence

Dexter Labs Corporation is building a financial network around **principal-centric accounting**: a financial architecture that organizes capital, economic authority, commitments and earned claims around the economic principal rather than the institution administering its account.

Capital providers, coordinators and producers can operate through independently controlled accounts while entering commitments that remain enforceable across changes in operational authority. This repository contains the execution records, program source and reproducible tests behind that architecture.

[Company reference](https://dexter.cash/llms.txt) · [Evidence index](research-index.json) · [Claims and evidence](releases/2026-12-01/CLAIMS.md)

## What the records show

<a id="featured-evidence--december-1-2026"></a>
<a id="economic-organization-and-independent-financing"></a>

**Independently assembled productive enterprises.** Fourteen independent economic principals formed a three-level production and financing chain. A customer bought an outcome worth 1,000,000, with separate lenders and credit issuers at each level. Every supplier was paid directly from its order's backing without waiting for payment from the level above. Every balance reconciled to the unit. In a second run with failed and partial deliveries, an inspector's decision and changes of agent, the programs refused all 25 attempted violations. [Enterprise record](releases/2026-12-01/README.md)

**Seller payment without borrower credit risk.** A lender takes the risk that a borrower does not repay and is paid interest for it; the seller takes none. The seller collected its last 600,000 after both debtors stopped repaying and the lender switched its facility off. The lender's attempt to reclaim the promised funds was refused. [Non-payment record](releases/2026-12-01/non-payment/README.md)

<a id="capital-ownership-and-backing"></a>

**Productive capital under independent ownership.** In nine Solana mainnet transactions, Dexter's Vault program demonstrated an owner's dollars moving into a yield-bearing token and back, under the owner's passkey and inside the owner's wallet. The accompanying test demonstrated that purchases leaving insufficient stablecoin to cover existing obligations are refused. [Mainnet record and program rule](releases/2026-11-17/README.md)

**Shared backing.** One lender wallet of 150,000 backed two sellers. The order that would have overdrawn it was refused, and the lender could withdraw unused backing only after the seller released it. [Shared-reserve record](releases/2026-11-18/shared-reserve/README.md)

<a id="account-foundations"></a>
<a id="commercial-commitments-delivery-and-settlement"></a>
<a id="what-the-programs-refused"></a>

**Enforceable commercial commitments.** An order binds only when the owner's permission, the backing and the seller's agreed terms pass together. The program refused 23 orders with one fact wrong in each attempt: eight for permission, five for backing and ten for the seller or terms. A key with no role in the accepted order then collected the seller's earned 60,000. [Commit record](releases/2026-11-18/README.md)

<a id="independent-authority-and-account-continuity"></a>

**Portable economic authority.** After an owner revoked its agent, the agent's next order was refused, the seller still collected 160,000 on its earlier orders, and a new agent placed the next one. [Revocation record](releases/2026-11-18/revocation/README.md) · [Account recovery](releases/2026-11-06/recovery/README.md)

**Payment cannot be redirected by the operator.** On Solana mainnet, Dexter signed a payout to the wrong recipient with its own payment key. The program refused it, and the approved store collected the claim. [Mainnet record](excerpts/records.md#the-oct-30-mainnet-record)

<a id="public-network-account-verification"></a>

**Public-network verification.** On Solana devnet the Account programs matched their builds byte for byte, accepted 62 of 74 transactions and refused the 12 that broke a rule. [Devnet run](releases/2026-11-19/devnet/README.md)

The [claims map](releases/2026-12-01/CLAIMS.md) connects ten claims to their supporting records, conventional alternatives and falsification criteria.

## Evidence library

<a id="explore-the-evidence"></a>
<a id="december-1--enterprise-and-credit"></a>
<a id="november-19--settlement-and-public-network-verification"></a>
<a id="november-18--commitments-authority-and-backing"></a>
<a id="earlier-records-and-related-research"></a>

- [December 1](releases/2026-12-01/README.md) — enterprise and credit.
- [November 19](releases/2026-11-19/README.md) — settlement, public-network verification and [Account program source](releases/2026-11-19/source/README.md).
- [November 18](releases/2026-11-18/README.md) — commitments, delivery, authority and backing.
- [November 17](releases/2026-11-17/README.md) — productive capital.
- [November 6](releases/2026-11-06/README.md) — collection, recovery and end-to-end purchase.

[Research index (JSON)](research-index.json) — the complete index of results, collections, execution environments and supporting files for software and AI agents. [Browse by research area](EVIDENCE.md).

## Check them yourself

[Download the December 1 evidence package](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/dexter-article-evidence-2026-12-01.zip) · [SHA-256 checksum](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/SHA256SUMS) · [Reproduction harness](releases/2026-12-01/harness/README.md).

```sh
curl -LO https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/dexter-article-evidence-2026-12-01.zip
curl -LO https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/SHA256SUMS
sha256sum -c SHA256SUMS    # on macOS: shasum -a 256 -c SHA256SUMS
```

## Where the records ran

Each release guide identifies its source revision, execution environment and verification instructions. The enterprise and non-payment records ran the November 19 Account binaries in a local Solana virtual machine with synthetic tokens. Amounts in those records are synthetic token units. The public devnet executions used the Account programs; the mainnet records used the earlier Vault program. The devnet deployment's upgrade authority and other execution details are documented in the [claims map](releases/2026-12-01/CLAIMS.md).

## Articles

[**Turns Out the Impasse Was a Tech Problem**](https://x.com/BranchManager69/status/2123118207779143791) · [Article evidence](articles/the-account-inversion/README.md) · [Article catalog](articles/index.json)

---

[Dexter](https://dexter.cash) · [Documentation](https://docs.dexter.cash) · [Dexter-DAO](https://github.com/Dexter-DAO)

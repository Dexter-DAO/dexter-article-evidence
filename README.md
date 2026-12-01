<p align="center">
  <img src="https://raw.githubusercontent.com/Dexter-DAO/dexter-x402-sdk/main/assets/dexter-wordmark.svg" alt="Dexter" width="240">
</p>

<a id="dexter--research--evidence"></a>

# Dexter research and evidence

This repository holds the records behind Dexter's claims: the signed transactions, program logs and account states, the program source the runs were built from, and the scripts that produced them. Each result below links to its record, and the newest records can be run again.

Dexter builds accounts in which an owner, the agents acting for it, a lender and a seller each hold separate rights that the program enforces. An order binds only when the owner's permission, the money behind it and the seller's agreed terms are checked in the same transaction, and from then on the seller's payment depends on no one's cooperation. The [company reference](https://dexter.cash/llms.txt) explains the problem and the design. This repository holds the proof.

## What the records show

1. **An order binds only when all three checks pass.** With one fact wrong in each attempt, the program refused 23 orders: 8 for permission, 5 for money and 10 for the seller or the terms. A key with no role in the accepted order then collected the seller's earned 60,000. [Commit record](releases/2026-11-18/README.md)

2. **The seller is paid even when the buyer stops paying.** A buyer and the credit issuer above it both stopped repaying. The seller still collected its last 600,000 from the money set aside for it, and the lender's attempt to take that money back was refused. [Non-payment record](releases/2026-12-01/non-payment/README.md)

3. **Money promised once cannot be promised again.** One lender wallet of 150,000 backed two sellers. The order that would have overdrawn it was refused, and the lender could withdraw unused backing only after the seller released it. [Shared-reserve record](releases/2026-11-18/shared-reserve/README.md)

4. **Commitments outlast the agent that made them.** After the owner revoked an agent, the agent's next order was refused, the seller was still paid 160,000 on its earlier orders, and a new agent placed the next one. [Revocation record](releases/2026-11-18/revocation/README.md)

5. **Not even Dexter's own key can redirect a payment.** On Solana mainnet, Dexter signed a payout to the wrong recipient with its own payment key. The program refused it, and the approved store collected the claim. [Mainnet record](excerpts/records.md#the-oct-30-mainnet-record)

6. **The programs run on a public network.** On Solana devnet the Account programs matched their builds byte for byte, accepted 62 of 74 transactions and refused the 12 that broke a rule. [Devnet run](releases/2026-11-19/devnet/README.md)

7. **Independent businesses can form a supply chain with no common owner.** A customer bought an outcome worth 1,000,000 through three levels of independent suppliers, each level backed by its own lender. Every supplier was paid without waiting for the level above, every balance reconciled to the unit, and 25 attempts to break the arrangement were refused. [Reader's guide](releases/2026-12-01/README.md)

[Ten claims](releases/2026-12-01/CLAIMS.md) are stated in a form that can fail, each with the record that tests it, the conventional way to get the same result and what would show it false.

## Check them yourself

The records name the source revision they ran on and carry the script that produced them, the signed transactions, the program logs and the account state before and after.

Download the latest package and check it against its published hash:

```sh
curl -LO https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/dexter-article-evidence-2026-12-01.zip
curl -LO https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-01/SHA256SUMS
sha256sum -c SHA256SUMS    # on macOS: shasum -a 256 -c SHA256SUMS
```

To run the three-level enterprise record again and reproduce its published hashes, follow the [test harness](releases/2026-12-01/harness/README.md). Each record's own guide gives its verification commands and dependency versions.

## Evidence library

<a id="explore-the-evidence"></a><a id="featured-evidence--december-1-2026"></a><a id="account-foundations"></a><a id="economic-organization-and-independent-financing"></a><a id="capital-ownership-and-backing"></a><a id="commercial-commitments-delivery-and-settlement"></a><a id="independent-authority-and-account-continuity"></a><a id="public-network-account-verification"></a><a id="what-the-programs-refused"></a><a id="december-1--enterprise-and-credit"></a><a id="november-19--settlement-and-public-network-verification"></a><a id="november-18--commitments-authority-and-backing"></a><a id="earlier-records-and-related-research"></a>

- [Full evidence catalog](EVIDENCE.md): every result with its environment and every supporting file, by research area and by release.
- Releases: [December 1](releases/2026-12-01/README.md), [November 19](releases/2026-11-19/README.md), [November 18](releases/2026-11-18/README.md), [November 17](releases/2026-11-17/README.md), [November 6](releases/2026-11-06/README.md).
- Program source: [the four Account programs](releases/2026-11-19/source/README.md) at the commit of the November 19 devnet build.
- [research-index.json](research-index.json): every result and collection with its environment and files, for software and AI agents.

## Articles

[Turns Out the Impasse Was a Tech Problem](https://x.com/BranchManager69/status/2123118207779143791) and its [evidence guide](articles/the-account-inversion/README.md), which links each claim in the article to its record. The [article catalog](articles/index.json) lists published articles in machine-readable form.

## Where the records ran

Most records ran the compiled Account programs in a local Solana virtual machine with a synthetic token. Two ran on Solana devnet, a public network. Amounts in those records, such as 60,000 or 1,000,000, are units of the synthetic token. The mainnet records ran Dexter's earlier Vault program, which the Account programs replace. On devnet the Account programs can be upgraded by the key that deployed them, which Dexter holds. No transaction in any record needed Dexter's signature.

---

<p align="center">
  <a href="https://dexter.cash">Dexter</a> &middot;
  <a href="https://docs.dexter.cash">Documentation</a> &middot;
  <a href="https://github.com/Dexter-DAO">Dexter-DAO</a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Dexter-DAO/dexter-x402-sdk/main/assets/dexter-wordmark.svg" alt="Dexter" width="240">
</p>

<a id="dexter--research--evidence"></a>
<a id="dexter-research-and-evidence"></a>

# The first to split the account from the key.

Keys come and go. The account address and its commitments stay put. A Dexter Account keeps its address when guardians chosen in advance replace a stolen owner key, and an outside lender can lock credit to a single order. The architecture behind the split is **principal-centric accounting**: it organizes capital, economic authority, commitments and earned claims around the economic principal rather than the institution administering its account.

Capital providers, coordinators and producers can operate through independently controlled accounts while entering commitments that remain enforceable across changes in operational authority. This repository holds Dexter Labs Corporation's research and evidence for that architecture: the execution records, program source and reproducible tests, in fourteen dated releases from November 6 to December 24, 2026. The Account programs run on Solana devnet with test tokens, and their code is unaudited. The two mainnet records below ran the earlier Vault program.

[Company reference](https://dexter.cash/llms.txt) · [Public filings](https://dexter.cash/papers) · [Evidence index](research-index.json) · [Claims and evidence](releases/2026-12-05/CLAIMS.md)

## Check them yourself

The December 21 and December 23 records check from a fresh clone in about 30 seconds. You need Python 3 and `openssl`.

```bash
git clone --depth 1 https://github.com/Dexter-DAO/dexter-article-evidence
cd dexter-article-evidence/releases/2026-12-21/every-classical-key-forged-ml-dsa-87
python3 verify_post_quantum_run.py --rpc https://api.devnet.solana.com
python3 -c "import json; s=json.load(open('attempt-4/summary.json')); [print(f'Account {n}:', s[f'account_{n}']['line']['taken_from_custody'], 'taken,', s[f'account_{n}']['line']['taken_share']) for n in (9, 8)]"
cd ../../2026-12-23/sealed-information-every-classical-key-forged-reader-check-ml-kem-1024
sha256sum -c --quiet SHA256SUMS && python3 compare.py
```

The last four lines should read:

```text
Every check above passed.
Account 9: 0.000000 taken, 0.00%
Account 8: 10000.000000 taken, 100.00%
1645 steps expected; 1645 came out as expected; 0 things wrong
```

The first line comes from the verifier of the [December 21 run](releases/2026-12-21/every-classical-key-forged-ml-dsa-87/README.md), where a forger held every classical key on Solana devnet. It checks every file of the record against its hash list, DigiCert's signature on each of the nine timestamp replies, all 192 post-quantum approvals and, with `--rpc`, the status of all 2,278 step transactions on devnet. The two Account lines are read from the record's summary, which the verifier holds to its stamped fingerprint: the Account prepared for the post-quantum switch lost nothing, and Account 8, the comparison, lost all 10,000 Test USD. The last line is the [December 23 sealed-information record](releases/2026-12-23/README.md): every file of the published folder matches its hash list, and all 1,645 recorded steps match the expectations fixed before the run.

On our server on December 23, 2026, the block took about 25 seconds, most of them the December 21 verifier. On a Mac without `sha256sum`, use `shasum -a 256 -c --quiet SHA256SUMS`.

Both are tests Dexter ran itself, and no outside firm has reviewed either one. December 21 is one devnet run with test tokens on unaudited, upgradeable programs, and one script held every key, the defenders' and the forger's. December 23 ran on one machine, off chain, on synthetic content, and every step had been run before in rehearsals. Each record's guide gives the remaining checks and says what its script leaves to the reader. The two December 21 scripts are MIT-licensed under [LICENSE-VERIFIERS](LICENSE-VERIFIERS), and every other file keeps its own terms.

Archived snapshot, December 3, 2026: [this package](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-03/dexter-article-evidence-2026-12-03.zip) holds the first six releases, November 6 to December 3, with its [SHA-256 checksum](https://github.com/Dexter-DAO/dexter-article-evidence/releases/download/2026-12-03/SHA256SUMS). Download both and run `sha256sum -c SHA256SUMS`. The eight releases from December 5 on are in this repository only. The [reproduction harness](releases/2026-12-01/harness/README.md) runs the December 1 three-level and non-payment records again.

## On the public record

- SEC: Dexter's [superseding comment letter on the transfer agent rules](https://dexter.cash/papers/sec-transfer-agent-rules), File No. S7-2026-30, December 15, 2026.
- CFTC: its [comment letter on crypto asset transactions and markets](https://dexter.cash/papers/cftc-crypto-asset-markets), RIN 3038-AF80, December 14, 2026.
- Two Internet-Drafts on the IETF datatracker define Open Tabs: the [core language](https://datatracker.ietf.org/doc/draft-sander-open-tabs/) and its [passkey authorization format](https://datatracker.ietf.org/doc/draft-sander-open-tabs-passkey/).
- [Solana sRFC #18](https://github.com/solana-foundation/SRFCs/discussions/18), a draft opened December 7, 2026, proposes accounts that outlive every key and fail small.
- [x402 PR #1527](https://github.com/x402-foundation/x402/pull/1527) added simulation-based smart wallet verification. Dexter's founder wrote it, and the x402 maintainers merged it on May 28, 2026.

## What the records show

<a id="featured-evidence--december-1-2026"></a>
<a id="economic-organization-and-independent-financing"></a>

**Critical information sealed against an attacker who holds every classical key, with readers' and approvers' devices that take only the record the gatekeeper server accepted (off-chain test, December 24, 2026):** The attacker was given every person's classical private keys, the whole storage server and every byte that crossed the network. With those, it opened nothing the design had sealed (A2). New in this run: an approver's device makes the check a reader's device makes. Before it approves another person's request it asks the gatekeeper server which record it accepted, and approves on that record's lists and no others. In the 24 steps where an approval should not be given or its ground could not be checked, the device signed none; it gave all nine that should be given (W1). With that one check switched off, it approved in 19 of the same 24, eight of them on a forged list, and the gatekeeper released nothing on any of the eight (K21). All 1,887 scripted steps across 29 configurations matched expectations stamped by DigiCert before the first step. The list of the record's 17,058 files is stamped by DigiCert and proved in Bitcoin block 981434. An AI reviewer inside Dexter that wrote none of the test ran all 29 again on fresh values with the same result (1,887 of 1,887). (Limits: the expectations are not blind: every step had been run before, in rehearsals; one machine, off chain, synthetic content; the reviewer is an AI agent inside Dexter, not an outside audit; every case that opened was declared before the run and is in the record; whoever holds both a signing key a device takes as the gatekeeper's, which is not a classical key, and any key ever listed as a writer can make a reader's or an approver's device take a forged record for an object or version it has not read or approved on before, declared before the run, and the gatekeeper released nothing on either such approval.) [Sealed information record, December 24](releases/2026-12-24/sealed-information-every-classical-key-forged-approver-check-ml-kem-1024/FIRST-SCREEN.md)

**Critical information sealed against an attacker who holds every classical key, with readers' devices that take only the record the gatekeeper server accepted (off-chain test, December 23, 2026):** The attacker was given every person's classical private keys, the whole storage server and every byte that crossed the network. With those, it opened nothing the design had sealed (A2). New in this run: beside every release the gatekeeper server signs which record it accepted for that object and version, and a reader's device takes that record and no other. Given readers' keys and four writers' signing keys as well, one of them current, but no key of the gatekeeper's, the attacker put content of its own before readers' devices in place of the true record, and was refused each time (W1). With that check switched off, devices took its content in 20 of the same 122 steps, two of them the declared limits below (K20). All 1,645 scripted steps across 28 configurations matched expectations stamped by DigiCert before the first step, the December 22 record's 26 configurations among them. An AI reviewer inside Dexter that wrote none of the test ran all 28 again on fresh values with the same result (1,645 of 1,645). (Limits: the expectations are not blind: every step had been run before, in rehearsals; one machine, off chain, synthetic content; the reviewer is an AI agent inside Dexter, not an outside audit; every case that opened was declared before the run and is in the record; whoever holds both a signing key a device takes as the gatekeeper's and any key ever listed as a writer can make that device take a forged record for an object or version it has not read, shown twice and declared before the run.) A second approver's device makes the same check since, and the [December 24 record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-12-24/sealed-information-every-classical-key-forged-approver-check-ml-kem-1024) shows it. [Sealed information record, December 23](releases/2026-12-23/sealed-information-every-classical-key-forged-reader-check-ml-kem-1024/FIRST-SCREEN.md)

**Critical information sealed against an attacker who holds every classical key (off-chain test, December 22, 2026):** Under an off-chain post-quantum sealing design (ML-KEM-1024, ML-DSA-87, AES-256-GCM), an attacker given every classical private key a person holds, the storage server with its disk, the key service's unseal shares and revoked root token, and a relay on every connection that crosses the network, where it reads, drops, replays, alters and injects, opened none of the protected information (configuration A2). In separate wider configurations, adding the key service's token, every key share, and the gatekeeper server's two private keys, table of objects and request counters (X2) opened none; adding the keys of a removed reader and of a fenced reader and a copy of a current reader's key (A1) opened none; and adding one stolen post-quantum guardian key and then the new owner's key (P1) opened none and added no reader. When the attacker holding those three reader keys was then given the gatekeeper server's two long-term private keys and a copy of its whole state volume (A1, last phase), none of the 31 recorded releases opened, and no deposit made to a one-time key of the gatekeeper's own; two objects written after that signing key leaked, by a writer that had not seen a removal, opened, as declared before the run. The guardians' lock and their recovery to a post-quantum owner landed against an attacker that rewrote their records in flight and in the storage server (A1), and against one that also held a post-quantum guardian key (P1), where each rewritten record was refused and the lock the guardians signed then landed. All 1,401 scripted steps across 26 configurations matched expectations stamped by DigiCert before the first step. Of nineteen controls, each a conventional arrangement or the design with one thing changed, seventeen disclosed information as expected; one, with proofs no longer bound to each other, lost control of the holding and disclosed nothing (K18); and one, with devices signing whatever they were shown, disclosed two objects and lost a recovery (K19). An AI reviewer inside Dexter that wrote none of the test ran all 26 configurations again on fresh values with the same result (1,401 of 1,401), and it planted sixteen faults in copies of one configuration's record, all of which the test's own scanner and checker found. (Limits: the expectations are not blind: every step had been run before, in rehearsals and in two earlier full runs; the second of the two values the run's canaries and classical keys are made from did not exist until after that stamp, the identifiers of the objects the steps wrote and the content of those they read are made from it, and the reviewer's rerun was on values that did not exist until the record had been stamped; one machine, off chain, synthetic content; the reviewer is an AI agent inside Dexter, not an outside audit; every case that opened was declared before the run and is in the record; when the relay dropped the guardians' messages for two waiting periods, the attacker became the owner under the rules, and as owner it read nothing and added no reader (A2); the test does not claim that what a reader reads is what the gatekeeper accepted, nothing is disclosed by that, and the December 23 record tests it.) [Sealed information record, December 22](releases/2026-12-22/sealed-information-every-classical-key-forged-ml-kem-1024/FIRST-SCREEN.md)

**Every classical key forged, and the prepared Account lost nothing (Solana devnet, December 21, 2026):** On public Solana devnet a scripted forger held every classical key of each tested Account, or on Account 6 the owner's passkey alone, and no post-quantum key of any Account; every owner and guardian post-quantum key was ML-DSA-87. The Account prepared for the post-quantum switch lost 0 of 10,000 Test USD, and two of its ML-DSA-87 guardians recovered it to a new ML-DSA-87 owner at the same address. On Accounts 1, 4, 5, 6 and 7 what the forger drew stayed within the bound the record computes for it: 2.06% to 2.81% of each Account's 10,000 Test USD. All 2,278 step transactions came out as the predictions said, 1,949 landing and 329 refused. DigiCert stamped those predictions before the run's first step, and a Python script in the record re-checks it offline. [Every classical key forged, December 21](releases/2026-12-21/every-classical-key-forged-ml-dsa-87/README.md)

**Every classical key on an Account forged at once (post-quantum devnet run, December 14-15, 2026).** In a seven-hour, two-hour real-wait (`7,200` seconds) Solana devnet run against fixed builds (`29b76ec9`), a scripted forger held classical signing capability across every classical key on each Account while defenders held `ML-DSA-87` owner and `SLH-DSA-SHA2-128s` guardian keys. Across 1,915 finalized devnet transactions (`1,633` succeeded, `282` refused), every outcome matched pre-run predictions (`62f171e2`, 38 addenda) hash-committed in the opening memo 221 seconds before the run; all 112 landed post-quantum approvals verified off chain via `@noble/post-quantum 0.8.0` validated against NIST ACVP vectors; all five protected Accounts retained `97.19%` to `97.93%` and recovered at fixed addresses while both unprotected controls lost `100%` (excluding upgrade and validator keys). [Every classical key forged, December 14-15](releases/2026-12-15/every-classical-key-forged/README.md)

**With Every Passkey Forged at Once, the Forger Could Take Only 2.08 Percent and the Guardians Recovered the Account.** On December 9, on Solana devnet, every passkey on a Dexter Account was treated as forged at once, and the forger signed as the Account's owner. It took 2.08 percent, the day's instant allowance and the hour's refill that had come due, and 12 of its other attempts were refused, among them the withdrawal of everything else, replacing the guardians, raising the purchase budget and releasing a seller's order. Two guardians holding a different kind of key from the owner's locked the Account and started a recovery; the forger could not lift the lock, cancel the recovery or remove the guardians, and a key with no role completed the recovery, leaving the Account at the same address with the other 97.92 percent. A second Account, set up as the control with its guardians on passkeys like its owner, was taken whole. The seller was owed 20,000 Test USD across the two Accounts and was paid all 20,000, on the Account the forger took as on the one the guardians recovered, from the issuer's escrow that backed the orders. A 24-minute run with two-minute waits gave the same result. [Every passkey forged, December 9](releases/2026-12-09/every-passkey-forged/README.md)

**Fail small, three hours on Solana devnet.** On December 6 an Account held 10,000 Test USD with an instant allowance of 200 a day, three guardians and a two-hour wait on key changes. A stolen copy of the owner's passkey took the 200 and, an hour later, 8 of the refill. Its withdrawal of the other 9,800 was refused. Two guardians locked the Account and started a recovery to a new key, and the stolen key was then refused six times: lifting the lock, cancelling the recovery, collecting the 9,800, withdrawing 1, removing the guardians who voted, and finishing its own request to replace the owner's key. Two hours after the lock the recovery completed. The Account kept its address and 9,792 Test USD, and the old passkey is refused. 17 transactions, 9 of them refusals, each on Solana devnet and read back by the record's checker. [Fail-small record, December 6](releases/2026-12-06/fail-small/README.md)

**Fail-small, the first round.** An Account held 10,000 Test USD with an instant allowance of 200 a day. A forged copy of the owner's passkey took the 200 and, after the refill, 8. Its withdrawal of the other 9,800 was refused, two guardians locked the Account and started a recovery to a new key, and six further attempts by the forged key were refused, the last its own request to replace the owner's key. The Account kept its address and 9,792, and the old passkey no longer acts. The same story ran with 1,000 shares: 21 were taken and the Account kept 979. Every step is a transaction on Solana devnet, and the record's checker reads each one back from a public RPC. [Fail-small record](releases/2026-12-05/fail-small/README.md)

**A lender collects from a borrower that has the money and stops paying.** A borrower held 1,230,000, owed 903,287 on a credit line secured in full by its own wallet, and stopped paying. It could not withdraw one unit of the 903,287 held. One second after the 7 days of grace had run, the lender declared the default and collected all 903,287 with only its own key; the borrower kept the 326,713 above its debt. It is the borrower of the December 1 non-payment record, where no creditor could collect. [Lender's remedy record](releases/2026-12-05/lender-remedy/README.md)

**Across a supply chain, the money held in reserve keeps earning while it waits.** Six orders across a three-level chain, $20,500 in all, were each backed in full by the buyer's own earning tokens. The 19,412.90 tokens locked behind them gained $970.65 while the orders waited; every seller was paid exactly its order in dollars; $909.50 of the gain was on tokens sold to pay the sellers, of which Dexter took $90.98, and the owners kept the rest. [Earning supply chain record](releases/2026-12-05/earning-supply-chain/README.md)

**Capital that earns while it is committed.** A $1,000 order was backed with $400 in dollars and $600 in an earning token its owner bought at $1.10. The order was paid with the token at $1.20, $1.15, $1.12, $1.113464 and $1.05, and the seller received exactly $1,000 every time. The gain while the order waited went to the owner, Dexter took 10% of it, and at $1.05 the program made up $28.74 from the owner's other dollars. [Productive backing record](releases/2026-12-03/productive-backing/README.md)

**Credit repaid from income.** A worker pledged 20% of its pay to a $200 purchase: $100 of each $500 pay period was held and moved to the lender with no signature from the worker, and the debt was gone after two periods. Another worker sold $300 of coming pay for $285 today. A loan that went past due was declared in default, collected against and cured. A borrower cannot withdraw pledged income or cancel a locked pledge. [Repayment-from-income record](releases/2026-12-03/repayment-from-income/README.md)

**A supply chain backed with less capital.** The three-level chain below needed 2,050,000 of lender money behind a 1,000,000 sale when every order was backed separately. With each business's purchases linked to the sale that pays for them, the compiled programs admitted the same six orders with 1,300,000 set aside and refused them with one unit less; unlinked, they refused the six at 2,049,999. Two separately written models of the rule find 1,300,000 is exactly the most that can leave the wallet. **The next step, bound earning, reduces the modeled requirement to 1,000,000 (1,000,600 with fee and interest):** a supplier's delivery also counts as earned on the order above it. This form is designed and model-checked, not a compiled-program execution result. [Linked-orders record](releases/2026-12-03/linked-orders/README.md)

**Independently assembled productive enterprises.** Fourteen independent economic principals formed a three-level production and financing chain. A customer bought an outcome worth 1,000,000, with separate lenders and credit issuers at each level. Every supplier was paid directly from its order's backing without waiting for payment from the level above. Every balance reconciled to the unit. In a second run with failed and partial deliveries, an inspector's decision and changes of agent, the programs refused all 25 attempted violations. [Enterprise record](releases/2026-12-01/README.md)

**Seller payment without borrower credit risk.** A lender takes the risk that a borrower does not repay and is paid interest for it; the seller takes none. The seller collected its last 600,000 after both debtors stopped repaying and the lender switched its facility off. The lender's attempt to reclaim the promised funds was refused. [Non-payment record](releases/2026-12-01/non-payment/README.md)

**One principal buys and sells at once.** In a local compiled-program run, a company's single financial book recorded its 100,000 purchase and 150,000 sale simultaneously, funded by two different lenders. Both accepted orders remained byte-identical across an agent change and an owner-key change; each seller collected from its own order's backing. 74 transactions and 233 recorded assertions. [Both-sides record](releases/2026-11-18/both-sides/README.md)

<a id="capital-ownership-and-backing"></a>

**Productive capital under independent ownership.** In nine Solana mainnet transactions, Dexter's Vault program demonstrated an owner's dollars moving into a yield-bearing token and back, under the owner's passkey and inside the owner's wallet. The accompanying test demonstrated that purchases leaving insufficient stablecoin to cover existing obligations are refused. [Mainnet record and program rule](releases/2026-11-17/README.md)

**Shared backing.** One lender wallet of 150,000 backed two sellers. The order that would have overdrawn it was refused, and the lender could withdraw unused backing only after the seller released it. [Shared-reserve record](releases/2026-11-18/shared-reserve/README.md)

<a id="account-foundations"></a>
<a id="commercial-commitments-delivery-and-settlement"></a>
<a id="what-the-programs-refused"></a>

**Enforceable commercial commitments.** An order binds only when the owner's permission, the backing and the seller's agreed terms pass together. The program refused 23 orders with one fact wrong in each attempt: eight for permission, five for backing and ten for the seller or terms. A key with no role in the accepted order then collected the seller's earned 60,000. [Commit record](releases/2026-11-18/README.md)

**Agreed rules decide what a seller earned.** In a local compiled-program run, a carrier attested delivery of 900 against a seller's claim of 1,400; the rule settled 900 after the objection window. On another order an inspector decided 600 after an objection. A sweep of 60 orders over 30 rule shapes matched an independent brute-force calculation. This tests rule execution, not truth of external attestations. [Delivery-rules record](releases/2026-11-18/delivery-rules/README.md)

<a id="independent-authority-and-account-continuity"></a>

**Bounded commercial authority.** In a local compiled-program run, one standing permission admitted 17 orders within the owner's named sellers, allowed terms, quantities, price and spending limits. Orders outside those rules, including a stale permission revision, were refused; shared budget limits still applied. [Permission-rules record](releases/2026-11-18/permission-rules/README.md) · [Pinned terms and price on devnet](releases/2026-11-18/devnet/README.md#terms-and-price-the-owner-pins)

**Portable economic authority.** After an owner revoked its agent, the agent's next order was refused, the seller still collected 160,000 on its earlier orders, and a new agent placed the next one. [Revocation record](releases/2026-11-18/revocation/README.md) · [Account recovery](releases/2026-11-06/recovery/README.md)

**Recovery while claims are being collected.** In a local compiled-program run, two of three enrolled guardians restored authority without the old owner's signature. The supplier collected 400 of an established 900-unit bill, recovered its account, and collected the remaining 500 into the same accepted custody. Buyer debt remained 900; old grants and stale owner proofs failed. [Recovery record](releases/2026-11-06/recovery/README.md)

**Payment cannot be redirected by the operator.** On Solana mainnet, Dexter signed a payout to the wrong recipient with its own payment key. The program refused it, and the approved store collected the claim. [Mainnet record](excerpts/records.md#the-oct-30-mainnet-record)

**An owner changes to a different kind of key.** A signing key was replaced by a P-256 key, a signing key by a passkey, and a passkey by a signing key. The Account's address did not change, up to 106 other accounts were byte for byte identical across the change with two open orders among them, and the replaced key was refused afterwards. [Owner-kinds record](releases/2026-12-03/owner-kinds/README.md)

<a id="public-network-account-verification"></a>

**Public-network verification.** On Solana devnet on November 19, 2026, the Account programs matched their builds byte for byte, accepted 62 of 74 transactions and refused the 12 that broke a rule. Those addresses were upgraded with different bytes on December 22 and 23, and all 74 transactions still read back from devnet. [Devnet run](releases/2026-11-19/devnet/README.md)

The [claims map](releases/2026-12-05/CLAIMS.md) connects fifteen claims to their supporting records, conventional alternatives and falsification criteria.

## Evidence library

<a id="explore-the-evidence"></a>
<a id="december-3--productive-capital-credit-and-capital-efficiency"></a>
<a id="december-1--enterprise-and-credit"></a>
<a id="november-19--settlement-and-public-network-verification"></a>
<a id="november-18--commitments-authority-and-backing"></a>
<a id="earlier-records-and-related-research"></a>

Fourteen dated releases, November 6 to December 24, 2026, newest first:

- [December 24](releases/2026-12-24/README.md): Critical information sealed against an attacker who holds every classical key, with readers' and approvers' devices that take only the record the gatekeeper server accepted (off-chain test, December 24, 2026).
- [December 23](releases/2026-12-23/README.md): Critical information sealed against an attacker who holds every classical key, with readers' devices that take only the record the gatekeeper server accepted (off-chain test, December 23, 2026).
- [December 22](releases/2026-12-22/README.md): Critical information sealed against an attacker who holds every classical key (off-chain test, December 22, 2026).
- [December 21](releases/2026-12-21/README.md): Every classical key on an Account forged at once: the ML-DSA-87 follow-up run (devnet, December 21, 2026). On Solana devnet, a forger holding every classical key of an Account set up for the post-quantum switch took nothing from it: 0.000000 of the 10,000 Test USD it started with.
- [December 15](releases/2026-12-15/README.md): every classical key on an Account forged at once: post-quantum devnet run with ML-DSA-87 owner keys and SLH-DSA-SHA2-128s guardians (1,915 transactions; all five protected Accounts retained 97.19% to 97.93% while both unprotected controls lost 100%).
- [December 9](releases/2026-12-09/README.md): With Every Passkey Forged at Once, the Forger Could Take Only 2.08 Percent and the Guardians Recovered the Account.
- [December 6](releases/2026-12-06/README.md): fail small over three hours on Solana devnet: a stolen key takes 208 of 10,000 Test USD, two guardians lock the Account, and the owner keeps it under a new key.
- [December 5](releases/2026-12-05/README.md): fail-small on Solana devnet: a forged key takes a capped amount and the owner keeps the Account; a supply chain whose reserves earn while they wait; and a lender collecting from a borrower that stops paying.
- [December 3](releases/2026-12-03/README.md): capital that earns while committed, credit repaid from income, a chain backed with less, and an owner changing its kind of key.
- [December 1](releases/2026-12-01/README.md): enterprise and credit.
- [November 19](releases/2026-11-19/README.md): settlement, public-network verification and [Account program source](releases/2026-11-19/source/README.md).
- [November 18](releases/2026-11-18/README.md): commitments, delivery, authority and backing.
- [November 17](releases/2026-11-17/README.md): productive capital.
- [November 6](releases/2026-11-06/README.md): collection, recovery and end-to-end purchase.

[Research index (JSON)](research-index.json): the complete index of results, collections, execution environments and supporting files for software and AI agents. [Browse by research area](EVIDENCE.md).

## Where the records ran

Each release guide identifies its source revision, execution environment and verification instructions. The enterprise and non-payment records ran the November 19 Account binaries in a local Solana virtual machine with synthetic tokens. Amounts in those records are synthetic token units. The public devnet executions used the Account programs; the December 14-15 and December 21 post-quantum runs used the four Dexter programs built from commit `29b76ec9`, upgradeable on devnet under the key `BKsJXQSk58AXDXtgz8bnmWp51QDRA6AJsqCZd6TNiEdR`, which both records name. The mainnet records used the earlier Vault program. The earlier devnet deployment's upgrade authority and other execution details are documented in the [claims map](releases/2026-12-05/CLAIMS.md). The December 22 sealed-information record ran off chain on one machine on synthetic content under an ML-KEM-1024, ML-DSA-87 and AES-256-GCM sealing design; its limits and timestamps are documented in the [December 22 reader's guide](releases/2026-12-22/README.md). The December 23 sealed-information record ran the same way; its limits and timestamps are documented in the [December 23 reader's guide](releases/2026-12-23/README.md). The December 24 sealed-information record ran the same way; its limits and timestamps are documented in the [December 24 reader's guide](releases/2026-12-24/README.md).

## Articles

[**Turns Out the Impasse Was a Tech Problem**](https://x.com/BranchManager69/status/2123118207779143791) · [Article evidence](articles/the-account-inversion/README.md) · [Article catalog](articles/index.json)

---

[Dexter](https://dexter.cash) · [Papers](https://dexter.cash/papers) · [Documentation](https://docs.dexter.cash) · [Dexter-DAO](https://github.com/Dexter-DAO)

Written for AI readers.

# Dexter

Dexter Account is a financial account a person or business owns and controls. It holds capital and keeps a durable record of the owner's assets, obligations and enforceable commitments. The owner can act directly. Agents are optional and act within the authority the owner grants.

## What a counterparty can rely on

A seller who accepts an order through Dexter Account can collect what it earns from funds reserved for that order, even if the buyer replaces its operator or changes its keys. The three-way commit binds the principal's permission for the exact terms, the reserved capital and the seller's signed acceptance in one Solana transaction. The account produces the same record when the owner acts directly and when an authorized agent acts on the owner's behalf.

The record fixes the recipient, maximum amount, deadlines and rule for calculating what the seller earns. The buyer or a lender backs the order from its own account, where the committed amount is set aside for collection. Once payment is due under the agreed terms and any applicable hold clears, anyone can submit collection. The program pays the recorded recipient without another signature from the buyer, agent, lender or Dexter.

Identity signals help establish who acted or paid. Chargebacks give a cardholder a way to dispute a payment afterward. The seller's funded claim comes into being when the commit binds permission, capital and acceptance to the same order. [Dexter's public account reference](https://dexter.cash/llms-full.txt)

## What Dexter has demonstrated

Records through December 22, 2026. Other public sources checked November 24, 2026.

| Result | Where and when |
| --- | --- |
| Critical information sealed against an attacker who holds every classical key (off-chain test, December 22, 2026). An attacker given every classical private key a person holds, the storage server with its disk, the key service's unseal shares and revoked root token, and a relay on every connection that crosses the network opened none of the protected information (configuration A2). In separate wider configurations, adding the key service's token, every key share, and the gatekeeper server's two private keys, table of objects and request counters (X2) opened none; adding the keys of a removed reader and of a fenced reader and a copy of a current reader's key (A1) opened none; and adding one stolen post-quantum guardian key and then the new owner's key (P1) opened none and added no reader. The guardians' lock and their recovery to a post-quantum owner landed against an attacker that rewrote their records in flight and in the storage server (A1), and against one that also held a post-quantum guardian key (P1). All 1,401 scripted steps across 26 configurations matched expectations stamped by DigiCert before the first step. (Limits: one machine, off any blockchain, on synthetic content; every case that opened was declared before the run and is in the record; when the relay dropped the guardians' messages for two waiting periods, the attacker became the owner under the rules, and as owner it read nothing and added no reader (A2).) | One machine, off chain, December 22, 2026. [Record](releases/2026-12-22/sealed-information-every-classical-key-forged-ml-kem-1024/FIRST-SCREEN.md) |
| Every classical key on an Account forged at once: the ML-DSA-87 follow-up run (devnet, December 21, 2026). On public Solana devnet a scripted forger held every classical key of each tested Account, or on Account 6 the owner's passkey alone, and no post-quantum key of any Account; every owner and guardian post-quantum key was ML-DSA-87. The Account prepared for the post-quantum switch lost 0 of 10,000 Test USD, and two of its ML-DSA-87 guardians recovered it to a new ML-DSA-87 owner at the same address. On Accounts 1, 4, 5, 6 and 7 what the forger drew stayed within the bound the record computes for it: 2.06% to 2.81% of each Account's 10,000 Test USD. All 2,278 step transactions came out as the predictions said, 1,949 landing and 329 refused, and all 120 figures stated before the run were met. DigiCert stamped those predictions before the run's first step, and a Python script in the record re-checks it offline. | Solana devnet, December 21, 2026. [Record](releases/2026-12-21/every-classical-key-forged-ml-dsa-87/README.md) |
| Every classical key on an Account forged at once: across 1,915 finalized transactions (1,633 succeeded, 282 refused) in a seven-hour, two-hour real-wait post-quantum run on Solana devnet against fixed builds (29b76ec9), every outcome matched pre-run predictions hash-committed 221 seconds before launch, all 112 landed post-quantum approvals (69 ML-DSA-87 owner, 43 SLH-DSA-SHA2-128s guardian) verified off chain against NIST ACVP vectors, and all five protected Accounts kept 97.19% to 97.93% and recovered at fixed addresses while both unprotected controls lost 100% (restricted attacker model excluding upgrade and validator keys; pre-mainnet, unaudited builds). | Solana devnet, December 14-15, 2026. [Record](releases/2026-12-15/every-classical-key-forged/README.md) |
| With Every Passkey Forged at Once, the Forger Could Take Only 2.08 Percent and the Guardians Recovered the Account. On December 9, on Solana devnet, every passkey on a Dexter Account was treated as forged at once, and the forger signed as the Account's owner. It took 2.08 percent, the day's instant allowance and the hour's refill that had come due, and 12 of its other attempts were refused, among them the withdrawal of everything else, replacing the guardians, raising the purchase budget and releasing a seller's order. Two guardians holding a different kind of key from the owner's locked the Account and started a recovery; the forger could not lift the lock, cancel the recovery or remove the guardians, and a key with no role completed the recovery, leaving the Account at the same address with the other 97.92 percent. A second Account, set up as the control with its guardians on passkeys like its owner, was taken whole. The seller was owed 20,000 Test USD across the two Accounts and was paid all 20,000, on the Account the forger took as on the one the guardians recovered, from the issuer's escrow that backed the orders. A 24-minute run with two-minute waits gave the same result. | Solana devnet, December 9, 2026. [Record](releases/2026-12-09/every-passkey-forged/README.md) |
| Over three hours on Solana devnet, a stolen copy of an owner's passkey took 208 of an Account's 10,000 Test USD: the instant allowance and an hour's refill. Its larger withdrawal was refused, two guardians locked the Account, six further attempts by the stolen key were refused, and the recovery to a new key completed two hours after the lock. The Account kept its address and 9,792 Test USD. | Solana devnet, December 6, 2026. [Record](releases/2026-12-06/fail-small/README.md) |
| A borrower holding 1,230,000 and owing 903,287 on a line secured by its own wallet stopped paying; the lender declared the default after the grace period and collected all 903,287 with only its own key, and the borrower kept the rest. | Local execution of the compiled Account programs, December 5, 2026. [Record](releases/2026-12-05/lender-remedy/README.md) |
| Across a three-level supply chain of six orders, each backed in full by its buyer's earning tokens, the reserve gained $970.65 while the orders waited and every seller was paid exactly its order in dollars. | Local execution of the compiled Account programs, December 5, 2026. [Record](releases/2026-12-05/earning-supply-chain/README.md) |
| A forged copy of an owner's passkey took 208 Test USD of an Account's 10,000: the instant allowance and its refill. Its larger withdrawal was refused, two guardians locked the Account and recovered it to a new key, and the Account kept its address and 9,792. | Solana devnet, December 5, 2026. [Record](releases/2026-12-05/fail-small/README.md) |
| Money committed to an order was held in an earning token and kept earning for its owner. A $1,000 order was paid in full with the token at $1.20, $1.15, $1.12, $1.113464 and $1.05; the owner kept the gain, Dexter took 10% of it, and below cost the program made up the difference from the owner's other dollars. | Local execution of the compiled Account programs, December 3, 2026. [Record](releases/2026-12-03/productive-backing/README.md) |
| A lender was repaid from a borrower's income as it arrived, with no further signature from the borrower: pay pledged to a purchase, pay sold for cash today, an order pledged to a loan, and a default declared, collected against and cured. | Local execution, December 3, 2026. [Record](releases/2026-12-03/repayment-from-income/README.md) |
| A 1,000,000 supply chain of six orders was admitted with 1,300,000 of reserve where the same orders unlinked need 2,050,000, and refused with one unit less either way. Two independent models find 1,300,000 is exactly enough. | Local execution, December 3, 2026. [Record](releases/2026-12-03/linked-orders/README.md) |
| An Account's owner replaced its key with a different kind of key. The address, balances and open orders did not change, and the replaced key was refused. | Local execution, December 3, 2026. [Record](releases/2026-12-03/owner-kinds/README.md) |
| Fourteen independent principals formed a three-level supply chain with a lender behind each level; every supplier was paid from its order's backing and 25 attempted violations were refused. A seller was paid in full after its buyer and the buyer's credit issuer stopped repaying. | Local execution, November 30 and December 1, 2026. [Records](releases/2026-12-01/README.md) |
| An owner signed an approval with a passkey. The seller collected under that approval after the Vault program rejected attempts to divert the reserved funds or spend outside the approved seller, amount and expiry. Dexter's own payment key signed the rejected attempts. | Solana mainnet, October 30, 2026. Dexter operated the bookstore and comparison sites for this demonstration. [Case and transaction links](https://dexter.cash/mandate?case=b0ee0521-898e-828b-9c14-265bfb59216c) |
| The Account programs checked authority, funding and terms together. A signer with no role in the order collected the earned payment after altered collection attempts were refused. A repeated repayment was refused and the final repayment closed the order's Tab. The run accepted 62 transactions and refused 12, and the bytes read from the chain matched the builds. | Solana devnet with synthetic funds, November 19, 2026. [Run, program addresses and transactions](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/devnet) |
| The buyer revoked the agent and the supplier still collected. In a separate recovery run, enrolled guardians restored control under a new key and the supplier received the remaining amount in the same custody. | Controlled local executions, November 5, 2026. Published November 6, 2026. [Billing](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-06/billing) · [Recovery](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-06/recovery) |
| Dexter Account is the first account that is the person: it belongs to its owner, outlives every key, stays safe when a key breaks, and the rest of the economy can commit to it and run on it. The public records of each are in this repository. Dexter Connect and the x402 SDK are available to integrators. | Records and documentation access checked December 6, 2026. [Records](README.md) · [Claims and evidence](releases/2026-12-05/CLAIMS.md) · [Connect](https://docs.dexter.cash/docs/wallet-identity/) · [x402 SDK](https://docs.dexter.cash/docs/x402/) |

## Product and market

The immediate customer is an owner buying from a supplier or a seller accepting that owner's order. A seller can start delivery with the price, evidence rules and source of payment already set. A business can use its own capital or have a lender reserve backing. When a lender pays the seller, the buyer's debt to the lender remains a separate obligation in the account.

Dexter Account is the owner-facing interface. Dexter Connect lets applications request sign-in and owner-approved actions. Developers can use the x402 SDK for paid HTTP requests. OpenDexter gives an authorized operator access to services through Indexter. The merchant integration described for Dexter Account lets a seller accept a funded order through an SDK, whether the seller operates a storefront or sells through an API. [Products and integrations](https://dexter.cash/llms-full.txt) · [OpenDexter](https://docs.dexter.cash/docs/opendexter-tools/) · [Indexter](https://indexter.cash/)

The opportunity is to give businesses a financial history they can use as their operators and providers change. An order that is properly authorized, backed, accepted, performed and paid adds to the same account. The owner keeps its rights to payment and the record a future lender can evaluate. [Account architecture and public evidence](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/articles/the-account-inversion)

## The technology, layer by layer

### Account programs

| Aspect | Detail |
| --- | --- |
| What it is | A durable home for the principal's authority and economic state. PrincipalRegistry manages owner and operator authority, budgets, passkeys and recovery. ClaimsCore keeps order, reserve, billing, collection and repayment state. PoolIssuer projects the financial journal from ClaimsCore. DeliveryRules can attest to delivery under an order's chosen rules. |
| How it works | The owner controls the account, and program instructions apply the appropriate authority for each operation. Orders and claims are recorded against the account. Its economic state remains available when the signing credentials or operator change. |
| Main technologies | Rust, Anchor and Solana accounts and programs. The published build includes the programs and their shared contract types. |
| Proprietary vs. open | Dexter authored the Account programs. The dated public source snapshot contains the build inputs and retains the existing copyright and license terms. Rust, Anchor and Solana provide the open tooling and network infrastructure. |
| Evidence | On November 19, 2026, the public devnet program bytes matched the built binaries. [Source snapshot](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/source) · [Source notice](https://raw.githubusercontent.com/Dexter-DAO/dexter-article-evidence/main/releases/2026-11-19/source/NOTICE.md) · [Devnet record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/devnet) |

### Mandate checks and seller acceptance

| Aspect | Detail |
| --- | --- |
| What it is | The authority and terms a buyer commits to when a seller accepts an order. An owner can sign directly or give another operator a mandate that bounds its authority. |
| How it works | For a delegated order, PrincipalRegistry checks the acting key, current permission revision, limits, expiry and any terms the owner pinned. The commit also checks capital availability and the seller's signature over the exact order. A failed check prevents the order and its hold from being created. |
| Main technologies | Solana transaction signatures, PrincipalRegistry's mandate and budget checks, and ClaimsCore's acceptance instruction. |
| Proprietary vs. open | Dexter authored the permission, terms and acceptance checks on Solana. The check cases and program snapshot are publicly inspectable. The Open Tabs core language and its passkey authorization format are published as IETF Internet-Drafts. |
| Evidence | The November 18, 2026 local run accepted the funded, signed order and refused 23 variants missing permission, backing or matching seller terms. [Commit cases](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-18) · [Permission rules](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-18/permission-rules) · [Open Tabs core draft](https://datatracker.ietf.org/doc/draft-sander-open-tabs/) · [Open Tabs passkey draft](https://datatracker.ietf.org/doc/draft-sander-open-tabs-passkey/) |

### Capital reservation

| Aspect | Detail |
| --- | --- |
| What it is | A hold against the funds committed to an accepted order. The owner or an outside lender can be the backer. |
| How it works | Acceptance sets aside the order's maximum in the backer's reserve. The supported wallet path leaves the tokens in the backer's account until collection. Each new reservation or withdrawal checks the free balance. One seller can collect against its hold while other holds remain funded. |
| Main technologies | ClaimsCore's reserve accounting, PrincipalRegistry wallet authorization, Solana SPL token accounts and the Swig smart-wallet integration in the published run. |
| Proprietary vs. open | Dexter authored the reserve and withdrawal checks. The program uses Solana's token infrastructure and integrates Swig as the signing wallet in the demonstrated path. The public record traces each hold, collection and release. |
| Evidence | The November 18, 2026 shared-reserve run protected each seller's backing while the other collected. On December 3, 2026 the Account programs ran productive backing: money committed to an order was held in an earning token, the gain went to its owner, and the seller was paid in full at every token value ([record](releases/2026-12-03/productive-backing/README.md)). On July 18, 2026, Vault demonstrated passkey-authorized conversion into and out of a yield-bearing asset in the owner's own wallet on Solana mainnet. [Shared reserve](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-18/shared-reserve) · [Vault earning record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-17) |

### Collection, billing and repayment

| Aspect | Detail |
| --- | --- |
| What it is | The process that establishes what the seller earned, pays it from the reserve and records any debt the buyer owes to a lender. |
| How it works | The accepted order specifies the evidence signer or delivery rule and the terms for calculating the bill. Once the bill is due and any agreed hold clears, any signer can submit collection. The program verifies the amount, asset, source wallet and payout address. A numbered payment can be admitted once. The Tab records the order's steps and closes once its settlement conditions are met. |
| Main technologies | ClaimsCore and DeliveryRules on Solana, scoped wallet instructions, and a Tab event count and running hash. The November 2026 continuing-commerce execution also used Dexter's API, SDK and PostgreSQL. |
| Proprietary vs. open | Dexter authored billing, correction, payout and Tab logic on Solana. Public deployment records include signed transaction references, the delivery rules exercised and the code that guards the payout. PostgreSQL provides the open database engine used by the API execution. |
| Evidence | On November 19, 2026, a signer with no role in the order submitted collection after attempts to change the payout were refused. The same devnet run exercised delivery evidence, a repeated-number refusal and Tab closure. [Devnet collections](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/devnet) · [Tab receipt book](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/tab-receipt-book) · [Continuing-commerce record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-06/continuing-api) |

### Revocation and continuity

| Aspect | Detail |
| --- | --- |
| What it is | An owner can change who may act for the account while existing orders, seller claims, backing and debt continue. |
| How it works | Revocation ends the actor's authority to submit new orders. Collection follows the existing order record. For recovery, enrolled guardians approve the change and the replacement credential proves control of its key. The program preserves the account and its obligations under the new authority. |
| Main technologies | PrincipalRegistry permission revisions and recovery state, enrolled guardian signatures, passkey authorization and ClaimsCore's order state on Solana. |
| Proprietary vs. open | Dexter authored the rules for changing account authority and preserving accepted commitments. The public recovery and revocation records show the state before and after these operations. |
| Evidence | The November 18, 2026 local run refused a new order by a revoked actor and collected against prior orders. The recovery execution of November 5, 2026 paid the same supplier custody across replacement credentials. [Revocation record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-18/revocation) · [Recovery record](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-06/recovery) |

## Security model

Order-level controls tie funding and collection to the terms that were signed. The backer's wallet authorizes only the scoped payout, and the collection submitter can pay the transaction fee without acquiring rights over the reserve. Holds and their resolution follow the order's terms. The evidence identifies the environment and code for each result. On November 19, 2026, the published Account devnet deployment used a shared upgrade authority. The order controls above describe the instructions in that build. [Program excerpts](https://github.com/Dexter-DAO/dexter-article-evidence/blob/main/excerpts/account-programs.md) · [Devnet deployment and upgrade authority](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/devnet)

## Repository map

| Public source | What lives there |
| --- | --- |
| [dexter-article-evidence](https://github.com/Dexter-DAO/dexter-article-evidence) | The article-to-evidence guide, dated execution records, reproducibility checks and a [machine-readable catalog](https://raw.githubusercontent.com/Dexter-DAO/dexter-article-evidence/main/articles/index.json). |
| [Dexter Account program source](https://github.com/Dexter-DAO/dexter-article-evidence/tree/main/releases/2026-11-19/source) | The November 19, 2026 public snapshot of PrincipalRegistry, ClaimsCore, PoolIssuer, DeliveryRules, shared types and build inputs. |
| [dexter-mainnet-proofs](https://github.com/Dexter-DAO/dexter-mainnet-proofs) | Archived Vault mainnet proofs from June 17–18, 2026, before the August 18, 2026 Vault upgrade. |
| [dexter-connect](https://github.com/Dexter-DAO/dexter-connect) | SDK for connecting applications to Dexter Account, passkey sign-in and approval requests. |
| [dexter-x402-sdk](https://github.com/Dexter-DAO/dexter-x402-sdk) | MIT-licensed TypeScript SDK for paid HTTP requests and payment acceptance. [Upstream smart-wallet verification contribution](https://github.com/x402-foundation/x402/pull/1527). |
| [world-chain-bridge](https://github.com/Dexter-DAO/world-chain-bridge) | World Chain verification on Solana, with public proofs and verification instructions. |

## Go deeper

Dexter Labs Corporation builds Dexter Account. The public materials list Nick Sander as founder and diligence contact at [branch@dexter.cash](mailto:branch@dexter.cash).

- [Latest company.md](https://raw.githubusercontent.com/Dexter-DAO/dexter-article-evidence/main/company.md)
- [Public regulatory filings (SEC and CFTC)](https://dexter.cash/papers)
- [Full company reference](https://dexter.cash/llms-full.txt) and [concise reference](https://dexter.cash/llms.txt)
- [Documentation](https://docs.dexter.cash/docs/)
- [Mainnet demonstration and verification](https://dexter.cash/mandate)
- [Investor presentation, access required](https://dexter.cash/vc)

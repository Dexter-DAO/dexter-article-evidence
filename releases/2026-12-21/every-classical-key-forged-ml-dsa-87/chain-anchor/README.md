# The chain anchor: the memo and the last step, as devnet returned them

These files are devnet's own answers, saved on December 21, 2026 at about 22:14 UTC, after the run ended, with read-only calls to `https://api.devnet.solana.com`. Every call asked for commitment `finalized` and `maxSupportedTransactionVersion` 1.

## The memo, the run's first step transaction

- Signature `64BVZb2XAoZduHYjPKs1cEszoNRJfg83qSTTbkt1Tt7HKs4pCAA3mB2ewWjKqss5cwXWKqUSwFAtNsrcieDKTc3q`, at index 21, counting from 0, of its block's 33 signatures. Only D1's funding came before it.
- Slot 535,538,880; parent slot 535,538,879; block height 522,512,066.
- Block time 1797864791, which is 2026-12-21T14:53:11Z.
- Blockhash `EPdmd6ynhPSkVfEByKsAEsNPoHA3kQ5J6nkhL8PLQnRW`; previous blockhash `4Q5fVUZE9n8d7XPRMygteFEEV4meF6pkanthte2DjkUy`.
- `memo-transaction-json.json` and `memo-transaction-base64.json` are `getTransaction` in each encoding. `memo-block-535538880-base64.json` is `getBlock` with full transaction details, and `memo-block-535538880-signatures.json` is `getBlock` with signatures only.

The run's stamps before the memo are in `../attempt-4/stamps/`: DigiCert stamped the memo's line at 14:53:07Z and the list of the prediction files at 14:53:09Z, both before this block time.

## The run's last step

The close "G6 close 78aAtuPMsp (the former key: NS1 withdraws)" is the highest slot in `../attempt-4/transactions.json`. Only the sweep-back transfers came after it.

- Signature `4mmm7f2CzLcKKQuWM92zSvnnnR4hZp9jGPa1aMuA5AenV3sNoPW7mTi6JYZPY9ndPtxkj75SSt9HJpJ8wNg1YbkD`, at index 29, counting from 0, of its block's 39 signatures.
- Slot 535,647,835; parent slot 535,647,834; block height 522,619,579.
- Block time 1797890850, which is 2026-12-21T22:07:30Z.
- Blockhash `FgP4JwK4sZ76hqcjDmimPJY5CN1mgrsAjDJGXUYqgwJ7`; previous blockhash `AJBJFdV5g2yViMyeSuDvp7c4cT6d4oQwzueFt4bGo9ft`.
- `last-step-transaction-json.json`, `last-step-transaction-base64.json`, `last-step-block-535647835-base64.json` and `last-step-block-535647835-signatures.json`, as for the memo.

`anchors.json` gathers the fields above.

## The stamp on these files

`SHA256SUMS` holds the sha256 of the nine files above, `anchors.json` included. `SHA256SUMS.tsq` and `SHA256SUMS.tsr` are an RFC 3161 time stamp of `SHA256SUMS` by DigiCert, granted at 2026-12-21T22:14:30Z (serial 0x7939598EFE41A4EBEA06B89E896D4759). The request carried the sha256 only. This README was written for the release later, so the stamp does not cover it.

## How to check it

1. `sha256sum -c SHA256SUMS`
2. `openssl ts -verify -in SHA256SUMS.tsr -data SHA256SUMS -CAfile ../attempt-4/stamps/digicert-trusted-root-g4.pem -untrusted ../attempt-4/stamps/memo-line.txt.certs.pem`
3. While devnet keeps its history, ask any devnet node for the same signatures and slots (`getTransaction`, `getBlock`) and compare.

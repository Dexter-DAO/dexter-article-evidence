# Test harness for the November 19 build

These files let anyone run the [three-level record](../recursive-enterprise/README.md) and the [non-payment record](../non-payment/README.md) again and compare the results with the published ones. A run takes a few seconds and sends nothing to any network.

## Run it

From the root of this repository, with Python 3.12:

```sh
python3 -m venv rerun-env && rerun-env/bin/pip install solders==0.29.0 pycryptodome==3.23.0
mkdir rerun && cp -r releases/2026-11-19/source/foundation rerun/ && cp -r releases/2026-12-01/harness/. rerun/
cd rerun && mkdir out && ../rerun-env/bin/python foundation/onchain/tests/recursive_enterprise.py --record out
sha256sum out/case-index.json out/*.xz
mkdir out2 && ../rerun-env/bin/python foundation/onchain/tests/recursive_enterprise_nonpayment.py --record out2
sha256sum out2/case-index.json out2/*.xz
```

The first `sha256sum` prints three hashes. They equal the hashes of `case-index.json` and the two trace files in [../recursive-enterprise/SHA256SUMS](../recursive-enterprise/SHA256SUMS). The second prints two, equal to those of `case-index.json` and the trace in [../non-payment/SHA256SUMS](../non-payment/SHA256SUMS). This was checked on December 1, 2026 in a folder holding only the published files. `out/record.json` differs between runs in one field, the wall-clock seconds the run took. Keep the Python environment outside the `rerun` folder as the commands do: the harness fingerprints every Python file under that folder, and the fingerprint is part of the trace.

## What is here

- `foundation/onchain/tests/`: the two scripts and the test modules they import, with `foundation/money/svm_common.py` and two model files under `foundation/money/model/`, at Dexter Account commits `2ea7d9de` and `7580e00d` (the two scripts) on top of `c1e1d156` (everything else).
- `.local/anchor/deploy/`: the four compiled programs of commit `c1e1d156`. ClaimsCore, PrincipalRegistry and PoolIssuer are byte for byte the programs on Solana devnet at the DEX addresses. The harness compares each binary with the hash in `build-receipt.json` before loading it, and compares the program source copied from the November 19 release with the build's recorded input hash.
- `.local/anchor/idl/`: the four interface files of that build, with `idl-receipt.json`.
- `foundation/swig/runtime/artifacts/swig-retained.so`: the Swig wallet program the lender wallets run on, sha256 `bb744d98…39c1`. Swig is Anagram's program. This is an earlier build of it, unmodified, included only so the run can be repeated.

The Python files and the compiled programs are Dexter Account files and retain their existing copyright; this release adds no license grant for them. `SHA256SUMS` lists every file in this folder.

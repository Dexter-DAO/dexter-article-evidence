# Expectations addendum 49 (HELD): how the run's post-quantum keys are made and kept

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings of Dec 16 and 17. **HELD from the release until MAIN COORDINATOR says the filing receipt is in.** The memo counts it in the addenda digest like every other addendum; the release carries its sha256 in `HELD.txt`, so the digest recomputes without it. Nothing here goes into any public record, memo text, summary or public repository before then.

## 1. The statement of procedure, as done

This is a statement of what the driver does. It is not a claim that the procedure meets any standard's wording, and no figure of the run can show it (section 3).

For every holder's ML-DSA-87 key in the run (each owner key N, each guardian key Q and Q2, Account 9's Q9a, Q9b, Q9c and N9, and the specimen):
1. **Generation.** A fresh 32-byte draw from the Linux kernel's generator (Python's `os.urandom`) is made for the key and passed to `ML-DSA.KeyGen_internal`. The pinned outside library (RustCrypto `ml-dsa` 0.1.3, through `tools/pq-sign`) computes it. No key is derived from a passkey or from any other key.
2. **Keeping.** The 32-byte seed is stored only encrypted: AES-256-GCM with a 96-bit random nonce. The key is 32 bytes from HKDF with SHA-384 over the passkey stand-in's secret, evaluated at its own salt label. The associated data binds the scheme, the parameter, the principal, the purpose and the key record's on-chain commitment (`key_hash`), so a sealed seed moved to another record, Account or role does not open. Each sealed seed is 64 bytes: a 4-byte header, the nonce, the ciphertext and the tag.
3. **The passkey is simulated in software.** Its stand-in secret is kept in the run's key file (`keys.json`, mode 600), in the same private state folder as the sealed seeds (`wrapped-keys.json`, mode 600). A key is opened from its sealed seed at each use and dropped after it.
4. **Nothing is erased.** The seed is never written to disk outside its sealed form. It is not wiped from memory, beyond being dropped from the library's in-memory cache.
5. **No FIPS 140 or SP 800-90 claim is made** for the generator, the cipher or the key derivation.

The code is `harness_a_wrap.py`, held whole with this addendum.

The forger's own post-quantum keys are not holders' keys. That covers its key in the run, Account 8's F1 and F2, and the wrong-key doors' keys. They are seeds drawn from `os.urandom` and kept in the same key file, under the forger's names.

**Addendum 41's line 72**, also held, words the generation as "FIPS 204 Algorithm 1, `ML-DSA.KeyGen`". The run makes no claim of conformance to that wording or to any other section. This addendum's section 1 is the statement of what was done.

## 2. Account 9's keys

Account 9's three guardian keys (Q9a, Q9b, Q9c) and its owner recovery key (N9) are made and kept exactly as in section 1. Each guardian key is held under its own guardian's passkey stand-in; N9 is held under the owner's. Each is registered at setup as an ML-DSA-87 key record (create, write in committed parts, seal, expand). The public text of addendum 47 names them as ML-DSA-87 keys only.

## 3. The figures W1 to W7, and what they cannot show

**n** is the number of holders' keys the run's store holds at the end. In this run that is 23:
- the 19 of addendum 41;
- Account 9's Q9a, Q9b, Q9c and N9.

**m** is what the forger holds, counted from the run's key file at the end:
- every Ed25519 key;
- every passkey's P-256 key;
- the forger's own post-quantum seeds, now including F1 and F2's;
- never a passkey's stand-in secret.

| # | Figure | Kind | Stated | Measured in the private state |
|---|---|---|---|---|
| W1 | each key record's public key, read from chain, differs from what attempt 2's derivation gives from its holder's passkey | EXACT | 23 of 23 | private-figures.W1 |
| W2 | each sealed seed opens with its holder's passkey secret, and the opened key equals the key read from chain | EXACT | 23 of 23 | private-figures.W2 |
| W3 | no sealed seed opens under another holder's passkey secret | EXACT | 506 of 506 refused (23 × 22) | private-figures.W3 |
| W4 | no sealed seed opens under the forger's material, each piece put through the same HKDF | EXACT | 23 × m of 23 × m refused | private-figures.W4 |
| W5 | the public keys are pairwise distinct | EXACT | 23 distinct | private-figures.W5 |
| W6 | sealed-seed size | EXACT | 64 bytes each | private-figures.W6 |
| W7 | the specimen: the unseal matches, the signature verifies outside the Registry, and the three negatives are refused at the GCM tag check | EXACT | all hold | private-figures.W7 |

**What these are.** They are checks of the run's own procedure, computed by the driver from secrets only the driver holds.
- Each record's key differs from what the old derivation would give.
- Each sealed seed opens only with its holder's secret, and gives the key on chain.
- The keys are distinct, and each sealed seed is its stated size.

**What they cannot show** (research's finding 11): how a key was generated. No output shows how a seed was drawn. Nor can any figure show that no copy of a secret exists outside the stated place, or that every key was handled as the specimen was. Those rest on the statement of procedure in section 1.

An outside reader can check, from devnet alone:
- that the key records exist;
- that each key hashes to its record's commitment;
- that the keys are pairwise distinct;
- that each key verifies the run's approvals with an implementation that is not the program's.

Once the specimen's values are released, the reader can check the specimen end to end.

# Expectations addendum 50: plain words, corrected

HARNESS A, Thu Dec 17, 2026, on MAIN COORDINATOR's rulings after research's reviewer read `fa6aa662`. It changes no step, no outcome, no refusal row and no stated figure. Nothing pushed is edited. **Every sentence below that could be lifted into public text is Branch's to word.** Source lines are from the frozen build `29b76ec9`, `programs/principal-registry/src/`.

## 1. "The classical end date" means a date already in force

Addendum 44 §1 and §2 and addendum 45 §2 say the classical end date stops the forger's replacement of the guardians. So do Account 8's title and `what_it_shows`. From the source, only a date **already in force when the change comes due** does that:
- Once the date is in force, a request under a classical owner key never matures by waiting (E1a, `protector.rs:543-546`). That covers a request to clear the date or move it later.
- A date set for a later time is not yet in force. The forged owner files a request to clear it (`change_protector`; every change of the date waits, `protector_ix.rs:217-241`), and that request matures by the same wait as the list change. Presented first, it lands. The list change then lands right behind it: `configure_recovery_policy` reads the date live (`recovery.rs:471`, `:499`), and with no date set, `:499-503` does not apply.

**In this run no outcome changes.**
- Account 4's and Account 9's dates are in force from setup.
- Accounts 1 and 7, S1 and F1 have theirs set by their guardians at their answer (t0 + 3,600 s). Each takes effect at once (`end_classical_family`, the date is the block's time), before any of the forger's requests comes due at t0 + W.

**Corrected, in plain words** (replacing 44 §1's and §2's and 45 §2's findings where they say "the classical end date"):
- "A forged owner's change to the guardians or their rule is stopped by a classical end date already in force when the change comes due, or by a guardians' quorum lock within the wait. With neither, it can replace the guardians with keys of its own."
- "Where nobody places a guardians' quorum lock within the wait, a forged owner can stretch the wait to 30 days and switch off pauses below quorum. If the true guardians then lock, the recovery takes the stretched 30 days. If they never lock within the wait, and no classical end date is already in force, the forger can also replace the guardians themselves."
- Account 8: "A post-quantum guardian and a post-quantum rule do not protect an Account on their own. Where no classical end date is in force and nobody places a guardians' quorum lock within the wait, a forged owner replaces the guardians with keys of its own, which meet any rule it writes, and then takes the whole custody with their approval. What stops it is a classical end date already in force when the change comes due, or a guardians' quorum lock within the wait. Account 3 shows the same outcome by another route."

## 2. "A guardian lock" means a guardians' QUORUM lock

What kills the forger's waiting requests is a guardians' **quorum** lock. It moves the quorum-lock sequence, and a ticket filed under the old sequence is refused when presented (`protector.rs:536-537`; `protector_ix.rs:800`).

A single guardian's pause does not move it. Under a pause, no waiting request is admitted except the owner's unlock and its end-date request (`protector.rs:599-600`, `waiting_admitted` at `:428-431`). But the forged owner's own unlock of a pause goes through the waiting lane (`protector_ix.rs:862-870`), and where no date is in force it matures by the wait. Once the pause is lifted, the forger's earlier requests were not killed: the filer sets their expiry and may set none (`protector_ix.rs:482`), and they land. **Each single guardian's pause delays the forger by one wait; none kills a request.**

Every sentence of addenda 44 and 45 that says "a guardian lock" or "a lock within the wait" means a guardians' quorum lock.

## 3. Addendum 47 §4: what one stolen post-quantum guardian key can do on Account 9

Addendum 47 §4 says Account 9's rule requires two post-quantum votes for every lock, and that a single stolen post-quantum guardian key meets none of them. **That is false for a pause.** Account 9's `lock_threshold` is 1, the run's setting (`harness_a_cast.Account.settings_value`), and MAIN COORDINATOR keeps it at 1. From the source, one stolen ML-DSA-87 guardian key:
- **can pause Account 9 alone.** Its one vote is post-quantum, so it is not blocked under E1b. It is no quorum under the rule (2, 2). The pause test, `lock_threshold > 0 && votes >= lock_threshold`, is met with one vote (`protector_ix.rs:716-731`, `:727`).
- **takes nothing.** A guardian's vote moves no money, and one vote clears no request: every clearance is a quorum under the rule (2, 2), which needs two post-quantum votes (`protector_ix.rs:599-603`; `recovery.rs:186-190`).
- **changes nothing of who controls the Account.** A recovery needs the rule (2, 2) at the recovery threshold (`recovery.rs:607-609`); so do the guardians' unlock (`protector_ix.rs:876-882`) and the guardians' end date (`protector_ix.rs:1052-1056`). A list change lands at once only when the current guardians clear it as such a quorum (`recovery.rs:491-495`). Any change the owner's key files waits, and under the classical passkey past the date it never matures by waiting (`protector.rs:543-546`), so it lands only cleared. A clearance of anything that touches recovery is a quorum at the recovery threshold under the rule (`protector_ix.rs:580-583`, `:599-603`). Each of these takes two post-quantum votes.

**What the pause costs, from the source:**
- **It never lapses on its own.** Only a quorum lock can lapse (`protector.rs:188-193`). A pause stands until it is lifted.
- **While it stands, no payment lands.** Every counted action, a cleared one included, is refused under any lock (`protector.rs:616`).
- **While the date is in force and the owner key is the classical passkey, lifting it takes two post-quantum guardians every time.** Either:
  - their quorum unlock (`protector_ix.rs:876-882`); or
  - their clearance of the owner's unlock request. That request never matures by waiting under a classical owner key (E1a, `protector.rs:543-546`). Because an unlock touches recovery, its clearance needs the recovery threshold with the rule: two post-quantum votes (`protector_ix.rs:580-583`, `:599`).
- **No cooldown follows an unlock** (`protector_ix.rs:886-887`), so the same stolen key can pause again at once.
- **Removing the stolen key is limited while the date is set.** The owner's unlock can carry a removal of the guardian who paused, but a removal that changes the set of post-quantum guardians is refused (`protector_ix.rs:900-904`). The remaining path is a guardian-list change that a current quorum clears at once (`recovery.rs:491-499`). It cannot land while the Account is locked (`recovery.rs:508`), so the pause must be lifted first.
- **After recovery to N9**, an ML-DSA-87 owner, N9's own unlock request matures by the wait W (`protector.rs:543-546` no longer applies). It lifts the pause at once only where the pause's votes would count for nothing (`protector_ix.rs:853-859`), and a post-quantum guardian's pause counts.

**In plain words:** "One stolen post-quantum guardian key can pause the prepared Account. It takes nothing and changes nothing of who controls it. But it stops payments, and while the end date is in force and the owner is still the passkey, lifting the pause takes two of the post-quantum guardians each time. That is part of the price of the zero."

This does not change Account 9's outcomes. The run's threat model holds no post-quantum key, and no step pauses Account 9.

**Corrected, addendum 47 §4's conditions sentence:** "Under the run's threat model: the forger holds every classical key of the Account and no post-quantum key. The Account's rule requires two post-quantum votes for every clearance, every quorum lock, every recovery and every change of control; a single post-quantum guardian key, stolen, meets none of them. One such key can pause the Account, because one post-quantum guardian alone may pause it (its pause threshold is 1): it takes nothing and changes nothing of who controls the Account. While the classical end date is in force and the owner key is the classical passkey, lifting that pause takes two post-quantum guardians each time, and no payment lands until they do."

## 4. The code texts

The driver's public texts carry the corrected words: Account 8's title and `what_it_shows`, and Account 9's conditions sentence. A search of the driver's other public strings found no other sentence that says "the end date" or "a lock" stops the forger.

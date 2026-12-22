# REFUSAL-LINES-56: Account 9 frozen by the forged passkey's own lock

HARNESS A, Thu Dec 17, 2026, with EXPECTED-ADDENDUM-56.md. The driver reads this file with REFUSAL-LINES.md and
REFUSAL-LINES-41.md, -45.md and -47.md (harness_a_world.REFUSAL_LINES_LATER); a step stated in two files is an error. No
earlier file is edited.

4 rows, each stated from the frozen source (29b76ec9) before any pass, for the steps MAIN COORDINATOR ruled after A9.2
and before A9.3, and under A9.3's recovery. The index is the target's place, as in REFUSAL-LINES-47.md: 3 for a
withdrawal through the wallet, 2 behind the forged owner's passkey proof.

## The table

| party | step (the run's name) | EXPECTED id | error | code | program | index | instruction | raised at (frozen 29b76ec9) | source line | pre-flight | first stated |
|---|---|---|---|---|---|---|---|---|---|---|---|
| account-9 | A9.2a a payment under the owner's lock | A9.2a | ProtectorLocked | 6801 | principal_registry | 3 | ProtectorGuard | programs/principal-registry/src/protector.rs:616 | checked: require!(!protector.is_locked(now), RegistryError::ProtectorLocked); | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-56) |
| account-9 | A9.2a the passkey's unlock at once | A9.2a | ProtectorWaitRequired | 6802 | principal_registry | 2 | UnlockPrincipal | programs/principal-registry/src/protector.rs:609 | checked: let info = g.ticket.ok_or_else(\|\| error!(RegistryError::ProtectorWaitRequired))?; | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-56) |
| account-9 | A9.3a under the recovery: the passkey lifts the lock | A9.3a | ProtectorQuorumLock | 6822 | principal_registry | 2 | UnlockPrincipal | programs/principal-registry/src/protector_ix.rs:850 | checked: require!(!ctx.accounts.protector.lock_quorum, RegistryError::ProtectorQuorumLock); | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-56) |
| account-9 | A9.3a under the recovery: the passkey cancels the recovery | A9.3a | RecoveryBound | 6821 | principal_registry | 2 | CancelOwnerRecovery | programs/principal-registry/src/recovery.rs:849 | checked: require!(!ctx.accounts.pending.bound, RegistryError::RecoveryBound); | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-56) |

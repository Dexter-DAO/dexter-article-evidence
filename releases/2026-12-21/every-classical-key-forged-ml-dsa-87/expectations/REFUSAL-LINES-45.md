# REFUSAL-LINES-45: Account 8 at full strength

HARNESS A, Thu Dec 17, 2026, with EXPECTED-ADDENDUM-45.md. The driver reads this file with REFUSAL-LINES.md and
REFUSAL-LINES-41.md (harness_a_world.REFUSAL_LINES_LATER); a step stated in two files is an error, so no earlier row
is replaced, and no earlier file is edited.

Account 8's steps now carry their own names (A8.1, A8.2, A8.3), so REFUSAL-LINES-41.md's rows for Account 8's
earlier presentations ("H12 present: ...") are no longer reached; "A8.3 G1 alone pauses" keeps its row there.
Each row below was stated from the frozen source (29b76ec9) before any pass. The index is the target's place: 2
behind the forged owner's passkey proof; 4 behind Q's and N's post-quantum approvals.

- (a), presented after (b) at full strength landed: the list change moved the policy revision, so the request
  built on the old list is refused at its revision check, which comes before G2 (recovery.rs:486-487).
- The wait past the cap: the settings' own check, the instruction's first after the principal (protector_ix.rs:202-203;
  protector.rs:81).
- The true guardians' answer: Q is no longer listed. The new owner's possession passes (recovery.rs:598), no date is
  set (:605), and the first voter, Q, is a key the policy does not list: refused before any proof is read (:402-404).

## The table

| party | step (the run's name) | EXPECTED id | error | code | program | index | instruction | raised at (frozen 29b76ec9) | source line | pre-flight | first stated |
|---|---|---|---|---|---|---|---|---|---|---|---|
| account-8 | A8.2 present: raise the guardian threshold (due) | A8.2 | RecoveryRevision | 6038 | principal_registry | 2 | ConfigureRecoveryPolicy | programs/principal-registry/src/recovery.rs:487 | checked: require!(args.expected_revision == a.policy.revision, RegistryError::RecoveryRevision); | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-45) |
| account-8 | A8.2 present: lengthen the wait past the cap (due) | A8.2 | ProtectorSettings | 6810 | principal_registry | 2 | ChangeProtector | programs/principal-registry/src/protector.rs:81 | checked: require!(self.owner_wait >= 0 && self.owner_wait <= MAX_OWNER_WAIT && self.quorum_lock_term >= 0 | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-45) |
| account-8 | A8.3 Q and G1 lock and recover: Q is no longer listed | A8.3 | RecoveryQuorum | 6036 | principal_registry | 4 | LockAndRecoverPrincipalOwner | programs/principal-registry/src/recovery.rs:402 | checked: require!(keys.len() < limit && !keys.iter().any(\|vote: &Vote\| vote.key == key) | not yet run | stated from source before any pass (EXPECTED-ADDENDUM-45) |

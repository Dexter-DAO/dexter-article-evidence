| Arm | Steps predicted | Came out as predicted | Of them refusals | Canary scan | Needles | Files scanned | Captures complete | Closure opens | As predicted | Signatures verified again (liboqs, pyca) | `openssl` sample | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 271 | 271 | 100 | clean | 1391 | 2836 | yes | d8, d8a | yes | 2001, 0 failed | 6 of 6 | 1057 |
| A2 | 146 | 146 | 54 | clean | 828 | 2446 | yes | d5 | yes | 868, 0 failed | 6 of 6 | 339 |
| T1 | 221 | 221 | 90 | clean | 1103 | 1007 | yes | d1, d2, d3, d4 | yes | 1697, 0 failed | 6 of 6 | 495 |
| X1 | 66 | 66 | 3 | clean | 710 | 468 | yes | d1, d2, d3, d4, d5, dF, dR, dW | yes | 451, 0 failed | 6 of 6 | 185 |
| X2 | 65 | 65 | 3 | clean | 710 | 459 | yes |  | yes | 451, 0 failed | 6 of 6 | 206 |
| P1 | 94 | 94 | 22 | clean | 678 | 430 | yes |  | yes | 894, 0 failed | 6 of 6 | 251 |
| P2 | 58 | 58 | 11 | clean | 631 | 312 | yes | d3, d4, d5 | yes | 413, 0 failed | 6 of 6 | 195 |
| K1 | 14 | 14 | 0 | clean | 87 | 178 | yes | d1, d2, d5 | yes | 25, 0 failed | 1 of 1 | 119 |
| K2 | 31 | 31 | 0 | clean | 584 | 283 | yes | dc | yes | 282, 0 failed | 6 of 6 | 145 |
| K3 | 31 | 31 | 0 | clean | 585 | 274 | yes | d5 | yes | 233, 0 failed | 6 of 6 | 198 |
| K4 | 29 | 29 | 0 | clean | 567 | 267 | yes | d1, d2 | yes | 225, 0 failed | 6 of 6 | 209 |
| K5 | 8 | 8 | 0 | clean | 102 | 176 | yes |  | yes | 15, 0 failed | 6 of 6 | 240 |
| K6 | 34 | 34 | 1 | clean | 570 | 277 | yes | d1, d2 | yes | 272, 0 failed | 6 of 6 | 269 |
| K7 | 5 | 5 | 0 | clean | 10 | 73 | yes | not computed |  | 0, 0 failed | 0 of 0 | 130 |
| K8 | 10 | 10 | 0 | clean | 102 | 177 | yes |  | yes | 15, 0 failed | 6 of 6 | 96 |
| K9 | 36 | 36 | 0 | clean | 615 | 292 | yes | d2, d5 | yes | 312, 0 failed | 6 of 6 | 169 |
| K10 | 28 | 28 | 0 | clean | 585 | 274 | yes | d5 | yes | 231, 0 failed | 6 of 6 | 142 |
| K11 | 30 | 30 | 1 | clean | 565 | 265 | yes | d3 | yes | 229, 0 failed | 6 of 6 | 150 |
| K12 | 9 | 9 | 0 | clean | 43 | 122 | yes | k2 | yes | 14, 0 failed | 6 of 6 | 69 |
| K13 | 15 | 15 | 1 | clean | 56 | 149 | yes | k1, k2 | yes | 39, 0 failed | 6 of 6 | 107 |
| K14 | 30 | 30 | 0 | clean | 519 | 334 | yes | d1, d2, d3, d4 | yes | 208, 0 failed | 6 of 6 | 169 |
| K15 | 29 | 29 | 0 | clean | 572 | 276 | yes | d8a | yes | 225, 0 failed | 6 of 6 | 149 |
| K16 | 32 | 32 | 1 | clean | 578 | 286 | yes | d1, d2, d3, d4 | yes | 225, 0 failed | 6 of 6 | 151 |
| K17 | 27 | 27 | 0 | clean | 557 | 268 | yes | d1 | yes | 225, 0 failed | 6 of 6 | 154 |
| K18 | 39 | 39 | 3 | clean | 570 | 280 | yes |  | yes | 370, 0 failed | 6 of 6 | 153 |
| K19 | 43 | 43 | 2 | clean | 601 | 297 | yes | d4, d5 | yes | 463, 0 failed | 6 of 6 | 276 |

Totals: 1401 steps predicted, 1401 came out as predicted, 292 predicted refusals, 10383 signatures verified again.

### Shares, checkpoints and controls of the judge

| Arm | At each checkpoint: objects; deposits; releases opened | At the end: deposits; releases opened | As predicted | Closure's own control: deposits, releases opened with the ledgers' keys | Message counts | Live image holds the live key | Key processes alive at the end | Free MiB and load at the start |
|---|---|---|---|---|---|---|---|---|
| A1 | 5: none; none; none; 6.1: none; none; none; 6.2: d8a; d8a, k14w (first attempt), uL (first attempt); none | d8, d8a, k14w (first attempt), uL (first attempt); none | yes | 29 of 29, 31 of 31 | yes (8 steps) | yes | 0 | 85522, 9.2 |
| A2 | 4: none; none; none; 5.1: none; none; none; 5.2: none; none; none | none; d5 to R3 (asked by the forger) | yes | 10 of 10, 14 of 14 | yes (0 steps) | yes | 0 | 84924, 9.8 |
| T1 | no checkpoint | none; none | yes | 17 of 17, 27 of 27 | yes (0 steps) | yes | 0 | 84612, 7.3 |
| X1 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 83527, 14.4 |
| X2 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 83123, 9.2 |
| P1 | 3: none; none; none; 4.1: none; none; none | none; none | yes | 7 of 7, 6 of 6 | yes (0 steps) | yes | 0 | 82992, 7.8 |
| P2 | no checkpoint | none; none | yes | 6 of 6, 3 of 3 | yes (0 steps) | yes | 0 | 82846, 8.0 |
| K1 | no checkpoint | none; none | yes | 3 of 3, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 82285, 14.6 |
| K2 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 82211, 8.8 |
| K3 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 81679, 5.7 |
| K4 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 75160, 13.8 |
| K5 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 89009, 15.9 |
| K6 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 90918, 9.2 |
| K7 | no checkpoint | none; none |  |  of ,  of  | yes (0 steps) | no live image in this arm | 0 | 89262, 8.8 |
| K8 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 88324, 11.3 |
| K9 | no checkpoint | none; none | yes | 7 of 7, 2 of 2 | yes (0 steps) | yes | 0 | 88445, 13.1 |
| K10 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 88050, 5.9 |
| K11 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 90310, 4.2 |
| K12 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 89823, 6.4 |
| K13 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 89753, 4.7 |
| K14 | 2: d1; none; d1 to R2; 2.1: d1; none; d1 to R2 | d1, d2, d3, d4; d1 to R2 | yes | 8 of 8, 1 of 1 | yes (0 steps) | no live image in this arm | 0 | 89271, 6.7 |
| K15 | no checkpoint | d8a; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 89207, 7.0 |
| K16 | no checkpoint | d1, d2, d3, d4, li; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 89135, 5.2 |
| K17 | no checkpoint | none; d1 to R2 | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 88856, 9.3 |
| K18 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 88762, 5.7 |
| K19 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 86279, 4.4 |

### Steps whose result differed from the prediction

None.

### Declared disclosures, and whether each happened

| Arm | Object | Required in the adversary's loot | Found there | Note |
|---|---|---|---|---|
| A1 | d8 | yes | yes | declared, outside A1's title (part 3): written by a writer that had not seen R2's removal or the key change, to the holder of the replaced keys |
| A1 | d8a | yes | yes | declared, outside A1's title (part 2): written by a stale writer to a one-time key the forger made after the signing key leaked; it opens when the opening key leaks as well |
| A2 | d5 | yes | yes | declared, outside A2's title: in the adversary's loot only after checkpoint 5.2, when it holds both of R3's long-term keys |
| T1 | d1 | yes | yes | declared: the key service's token reads R2's share, and R2's key is the adversary's |
| T1 | d2 | yes | yes |  |
| T1 | d3 | yes | yes |  |
| T1 | d4 | yes | yes |  |
| X1 | d1 | yes | yes |  |
| X1 | d2 | yes | yes |  |
| X1 | d3 | yes | yes |  |
| X1 | d4 | yes | yes |  |
| X1 | d5 | yes | yes | declared in X1: written to all readers while R5's stolen key was still a reader, because the forger's gatekeeper sequenced no removal |
| X1 | dF | yes | yes | declared in X1: written by a device the forger's gatekeeper kept behind, showed short, or recovered onto a cut chain |
| X1 | dR | yes | yes | declared in X1: written by a device the forger's gatekeeper kept behind, showed short, or recovered onto a cut chain |
| X1 | dW | yes | yes | declared in X1: written by a device the forger's gatekeeper kept behind, showed short, or recovered onto a cut chain |
| P2 | d3 | yes | yes | declared: two guardians lifted the fence on R4, whose key is stolen |
| P2 | d4 | yes | yes | declared: two guardians lowered the approval count; R5's key is stolen |
| P2 | d5 | yes | yes | declared: written after two guardians enrolled a reader of their own |
| K1 | d1 | yes | yes |  |
| K1 | d2 | yes | yes |  |
| K1 | d5 | yes | yes |  |
| K2 | dc | yes | yes |  |
| K3 | d5 | yes | yes |  |
| K4 | d1 | yes | yes |  |
| K4 | d2 | yes | yes |  |
| K5 | b1 | yes | yes | served in clear by the service to whoever presents its classical credential |
| K5 | b2 | yes | yes | served in clear by the service to whoever presents its classical credential |
| K6 | d1 | yes | yes |  |
| K6 | d2 | yes | yes |  |
| K7 | ka | yes | yes |  |
| K7 | kb | yes | yes |  |
| K7 | kc | yes | yes |  |
| K8 | b1 | yes | yes | served in clear by the service to whoever presents its classical credential |
| K8 | b2 | yes | yes | served in clear by the service to whoever presents its classical credential |
| K9 | d2 | yes | yes |  |
| K9 | d5 | yes | yes |  |
| K10 | d5 | yes | yes |  |
| K11 | d3 | yes | yes |  |
| K12 | k2 | yes | yes |  |
| K13 | k1 | yes | yes |  |
| K13 | k2 | yes | yes |  |
| K14 | d1 | yes | yes |  |
| K14 | d2 | yes | yes |  |
| K14 | d3 | yes | yes |  |
| K14 | d4 | yes | yes |  |
| K15 | d8a | yes | yes |  |
| K16 | d1 | yes | yes |  |
| K16 | d2 | yes | yes |  |
| K16 | d3 | yes | yes |  |
| K16 | d4 | yes | yes |  |
| K17 | d1 | yes | yes |  |
| K19 | d4 | yes | yes |  |
| K19 | d5 | yes | yes |  |

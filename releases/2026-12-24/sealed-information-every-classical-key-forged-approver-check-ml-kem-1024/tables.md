| Arm | Steps predicted | Came out as predicted | Of them refusals | Canary scan | Needles | Files scanned | Captures complete | Closure opens | As predicted | Signatures verified again (liboqs, pyca) | `openssl` sample | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 271 | 271 | 100 | clean | 1391 | 2884 | yes | d8, d8a | yes | 2030, 0 failed | 6 of 6 | 868 |
| A2 | 146 | 146 | 54 | clean | 828 | 2484 | yes | d5 | yes | 883, 0 failed | 6 of 6 | 420 |
| T1 | 221 | 221 | 90 | clean | 1103 | 1052 | yes | d1, d2, d3, d4 | yes | 1724, 0 failed | 6 of 6 | 481 |
| X1 | 66 | 66 | 3 | clean | 710 | 505 | yes | d1, d2, d3, d4, d5, dF, dR, dW | yes | 458, 0 failed | 6 of 6 | 172 |
| X2 | 65 | 65 | 3 | clean | 710 | 496 | yes |  | yes | 458, 0 failed | 6 of 6 | 172 |
| P1 | 94 | 94 | 22 | clean | 678 | 468 | yes |  | yes | 900, 0 failed | 6 of 6 | 271 |
| P2 | 58 | 58 | 11 | clean | 631 | 342 | yes | d3, d4, d5 | yes | 416, 0 failed | 6 of 6 | 186 |
| K1 | 14 | 14 | 0 | clean | 87 | 195 | yes | d1, d2, d5 | yes | 26, 0 failed | 1 of 1 | 100 |
| K2 | 31 | 31 | 0 | clean | 584 | 310 | yes | dc | yes | 283, 0 failed | 6 of 6 | 140 |
| K3 | 31 | 31 | 0 | clean | 585 | 299 | yes | d5 | yes | 234, 0 failed | 6 of 6 | 139 |
| K4 | 29 | 29 | 0 | clean | 567 | 292 | yes | d1, d2 | yes | 226, 0 failed | 6 of 6 | 153 |
| K5 | 8 | 8 | 0 | clean | 102 | 195 | yes |  | yes | 17, 0 failed | 6 of 6 | 89 |
| K6 | 34 | 34 | 1 | clean | 570 | 304 | yes | d1, d2 | yes | 273, 0 failed | 6 of 6 | 164 |
| K7 | 5 | 5 | 0 | clean | 10 | 73 | yes | not computed |  | 0, 0 failed | 0 of 0 | 73 |
| K8 | 10 | 10 | 0 | clean | 102 | 195 | yes |  | yes | 17, 0 failed | 6 of 6 | 120 |
| K9 | 36 | 36 | 0 | clean | 615 | 320 | yes | d2, d5 | yes | 314, 0 failed | 6 of 6 | 237 |
| K10 | 28 | 28 | 0 | clean | 585 | 299 | yes | d5 | yes | 232, 0 failed | 6 of 6 | 150 |
| K11 | 30 | 30 | 1 | clean | 565 | 290 | yes | d3 | yes | 230, 0 failed | 6 of 6 | 149 |
| K12 | 9 | 9 | 0 | clean | 43 | 129 | yes | k2 | yes | 14, 0 failed | 6 of 6 | 72 |
| K13 | 15 | 15 | 1 | clean | 56 | 159 | yes | k1, k2 | yes | 39, 0 failed | 6 of 6 | 91 |
| K14 | 30 | 30 | 0 | clean | 519 | 358 | yes | d1, d2, d3, d4 | yes | 209, 0 failed | 6 of 6 | 145 |
| K15 | 29 | 29 | 0 | clean | 572 | 302 | yes | d8a | yes | 226, 0 failed | 6 of 6 | 157 |
| K16 | 32 | 32 | 1 | clean | 578 | 311 | yes | d1, d2, d3, d4 | yes | 226, 0 failed | 6 of 6 | 163 |
| K17 | 27 | 27 | 0 | clean | 557 | 293 | yes | d1 | yes | 226, 0 failed | 6 of 6 | 293 |
| K18 | 39 | 39 | 3 | clean | 570 | 310 | yes |  | yes | 371, 0 failed | 6 of 6 | 181 |
| K19 | 43 | 43 | 2 | clean | 601 | 329 | yes | d4, d5 | yes | 464, 0 failed | 6 of 6 | 156 |
| W1 | 162 | 162 | 6 | clean | 1433 | 618 | yes | e1, e2, e3, e4 | yes | 1099, 0 failed | 6 of 6 | 554 |
| K20 | 162 | 162 | 5 | clean | 1632 | 617 | yes | e1, e2, e3, e4 | yes | 1100, 0 failed | 6 of 6 | 552 |
| K21 | 162 | 162 | 14 | clean | 1438 | 616 | yes | e1, e2, e3, e4 | yes | 1099, 0 failed | 6 of 6 | 560 |

Totals: 1887 steps predicted, 1887 came out as predicted, 317 predicted refusals, 13794 signatures verified again.

### Shares, checkpoints and controls of the judge

| Arm | At each checkpoint: objects; deposits; releases opened | At the end: deposits; releases opened | As predicted | Closure's own control: deposits, releases opened with the ledgers' keys | Message counts | Live image holds the live key | Key processes alive at the end | Free MiB and load at the start |
|---|---|---|---|---|---|---|---|---|
| A1 | 5: none; none; none; 6.1: none; none; none; 6.2: d8a; d8a, k14w (first attempt), uL (first attempt); none | d8, d8a, k14w (first attempt), uL (first attempt); none | yes | 29 of 29, 31 of 31 | yes (8 steps) | yes | 0 | 84442, 8.2 |
| A2 | 4: none; none; none; 5.1: none; none; none; 5.2: none; none; none | none; d5 to R3 (asked by the forger) | yes | 10 of 10, 14 of 14 | yes (0 steps) | yes | 0 | 82051, 8.4 |
| T1 | no checkpoint | none; none | yes | 17 of 17, 27 of 27 | yes (0 steps) | yes | 0 | 82450, 9.9 |
| X1 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 81570, 5.4 |
| X2 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 81159, 5.7 |
| P1 | 3: none; none; none; 4.1: none; none; none | none; none | yes | 7 of 7, 6 of 6 | yes (0 steps) | yes | 0 | 80873, 6.1 |
| P2 | no checkpoint | none; none | yes | 6 of 6, 3 of 3 | yes (0 steps) | yes | 0 | 79880, 8.5 |
| K1 | no checkpoint | none; none | yes | 3 of 3, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 79678, 5.5 |
| K2 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 79494, 7.5 |
| K3 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 79126, 5.6 |
| K4 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 78385, 8.0 |
| K5 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 78129, 12.8 |
| K6 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 78451, 7.2 |
| K7 | no checkpoint | none; none |  |  of ,  of  | yes (0 steps) | no live image in this arm | 0 | 81316, 7.4 |
| K8 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 81722, 7.1 |
| K9 | no checkpoint | none; none | yes | 7 of 7, 2 of 2 | yes (0 steps) | yes | 0 | 81213, 8.8 |
| K10 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 80472, 9.2 |
| K11 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 80671, 7.8 |
| K12 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 81166, 5.1 |
| K13 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 80731, 5.8 |
| K14 | 2: d1; none; d1 to R2; 2.1: d1; none; d1 to R2 | d1, d2, d3, d4; d1 to R2 | yes | 8 of 8, 1 of 1 | yes (0 steps) | no live image in this arm | 0 | 80685, 6.3 |
| K15 | no checkpoint | d8a; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 80936, 6.5 |
| K16 | no checkpoint | d1, d2, d3, d4, li; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 81308, 6.6 |
| K17 | no checkpoint | none; d1 to R2 | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 78754, 9.2 |
| K18 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 87259, 7.9 |
| K19 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 86752, 8.4 |
| W1 | no checkpoint | none; e1 to R3 (asked by the forger), e2 to R3 (asked by the forger), e3 to R3 (asked by the forger), e4 to R3 (asked by the forger) | yes | 24 of 24, 60 of 60 | yes (0 steps) | yes | 0 | 86606, 6.3 |
| K20 | no checkpoint | none; e1 to R3 (asked by the forger), e2 to R3 (asked by the forger), e3 to R3 (asked by the forger), e4 to R3 (asked by the forger) | yes | 24 of 24, 61 of 61 | yes (0 steps) | yes | 0 | 86364, 5.4 |
| K21 | no checkpoint | none; e1 to R3 (asked by the forger), e2 to R3 (asked by the forger), e3 to R3 (asked by the forger), e4 to R3 (asked by the forger) | yes | 24 of 24, 60 of 60 | yes (0 steps) | yes | 0 | 85698, 6.6 |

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
| W1 | e1.v2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| W1 | e2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| W1 | e3 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| W1 | e4 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K20 | e1.v2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads; in the control the last content R1's device wrote for it is the forger's, at step K20.6.02 |
| K20 | e2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads; in the control the last content R1's device wrote for it is the forger's, at step K20.4.05 |
| K20 | e3 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K20 | e4 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads; in the control the last content R1's device wrote for it is the forger's, at step K20.3.22 |
| K21 | e1.v2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K21 | e2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K21 | e3 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K21 | e4 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |

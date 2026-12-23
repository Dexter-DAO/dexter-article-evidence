| Arm | Steps predicted | Came out as predicted | Of them refusals | Canary scan | Needles | Files scanned | Captures complete | Closure opens | As predicted | Signatures verified again (liboqs, pyca) | `openssl` sample | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 271 | 271 | 100 | clean | 1391 | 2844 | yes | d8, d8a | yes | 2030, 0 failed | 6 of 6 | 968 |
| A2 | 146 | 146 | 54 | clean | 828 | 2452 | yes | d5 | yes | 883, 0 failed | 6 of 6 | 582 |
| T1 | 221 | 221 | 90 | clean | 1103 | 1015 | yes | d1, d2, d3, d4 | yes | 1724, 0 failed | 6 of 6 | 662 |
| X1 | 66 | 66 | 3 | clean | 710 | 474 | yes | d1, d2, d3, d4, d5, dF, dR, dW | yes | 458, 0 failed | 6 of 6 | 231 |
| X2 | 65 | 65 | 3 | clean | 710 | 465 | yes |  | yes | 458, 0 failed | 6 of 6 | 310 |
| P1 | 94 | 94 | 22 | clean | 678 | 436 | yes |  | yes | 900, 0 failed | 6 of 6 | 442 |
| P2 | 58 | 58 | 11 | clean | 631 | 316 | yes | d3, d4, d5 | yes | 416, 0 failed | 6 of 6 | 277 |
| K1 | 14 | 14 | 0 | clean | 87 | 180 | yes | d1, d2, d5 | yes | 26, 0 failed | 1 of 1 | 289 |
| K2 | 31 | 31 | 0 | clean | 584 | 285 | yes | dc | yes | 283, 0 failed | 6 of 6 | 239 |
| K3 | 31 | 31 | 0 | clean | 585 | 276 | yes | d5 | yes | 234, 0 failed | 6 of 6 | 181 |
| K4 | 29 | 29 | 0 | clean | 567 | 269 | yes | d1, d2 | yes | 226, 0 failed | 6 of 6 | 216 |
| K5 | 8 | 8 | 0 | clean | 102 | 179 | yes |  | yes | 17, 0 failed | 6 of 6 | 175 |
| K6 | 34 | 34 | 1 | clean | 570 | 279 | yes | d1, d2 | yes | 273, 0 failed | 6 of 6 | 443 |
| K7 | 5 | 5 | 0 | clean | 10 | 73 | yes | not computed |  | 0, 0 failed | 0 of 0 | 95 |
| K8 | 10 | 10 | 0 | clean | 102 | 178 | yes |  | yes | 17, 0 failed | 6 of 6 | 132 |
| K9 | 36 | 36 | 0 | clean | 615 | 296 | yes | d2, d5 | yes | 314, 0 failed | 6 of 6 | 315 |
| K10 | 28 | 28 | 0 | clean | 585 | 276 | yes | d5 | yes | 232, 0 failed | 6 of 6 | 203 |
| K11 | 30 | 30 | 1 | clean | 565 | 267 | yes | d3 | yes | 230, 0 failed | 6 of 6 | 206 |
| K12 | 9 | 9 | 0 | clean | 43 | 123 | yes | k2 | yes | 14, 0 failed | 6 of 6 | 79 |
| K13 | 15 | 15 | 1 | clean | 56 | 150 | yes | k1, k2 | yes | 39, 0 failed | 6 of 6 | 93 |
| K14 | 30 | 30 | 0 | clean | 519 | 336 | yes | d1, d2, d3, d4 | yes | 209, 0 failed | 6 of 6 | 401 |
| K15 | 29 | 29 | 0 | clean | 572 | 278 | yes | d8a | yes | 226, 0 failed | 6 of 6 | 381 |
| K16 | 32 | 32 | 1 | clean | 578 | 288 | yes | d1, d2, d3, d4 | yes | 226, 0 failed | 6 of 6 | 264 |
| K17 | 27 | 27 | 0 | clean | 557 | 270 | yes | d1 | yes | 226, 0 failed | 6 of 6 | 167 |
| K18 | 39 | 39 | 3 | clean | 570 | 282 | yes |  | yes | 371, 0 failed | 6 of 6 | 205 |
| K19 | 43 | 43 | 2 | clean | 601 | 299 | yes | d4, d5 | yes | 464, 0 failed | 6 of 6 | 223 |
| W1 | 122 | 122 | 6 | clean | 1209 | 517 | yes | e1, e2, e3, e4 | yes | 1041, 0 failed | 6 of 6 | 434 |
| K20 | 122 | 122 | 5 | clean | 1403 | 516 | yes | e1, e2, e3, e4 | yes | 1042, 0 failed | 6 of 6 | 536 |

Totals: 1645 steps predicted, 1645 came out as predicted, 303 predicted refusals, 12579 signatures verified again.

### Shares, checkpoints and controls of the judge

| Arm | At each checkpoint: objects; deposits; releases opened | At the end: deposits; releases opened | As predicted | Closure's own control: deposits, releases opened with the ledgers' keys | Message counts | Live image holds the live key | Key processes alive at the end | Free MiB and load at the start |
|---|---|---|---|---|---|---|---|---|
| A1 | 5: none; none; none; 6.1: none; none; none; 6.2: d8a; d8a, k14w (first attempt), uL (first attempt); none | d8, d8a, k14w (first attempt), uL (first attempt); none | yes | 29 of 29, 31 of 31 | yes (8 steps) | yes | 0 | 83397, 6.3 |
| A2 | 4: none; none; none; 5.1: none; none; none; 5.2: none; none; none | none; d5 to R3 (asked by the forger) | yes | 10 of 10, 14 of 14 | yes (0 steps) | yes | 0 | 83754, 14.0 |
| T1 | no checkpoint | none; none | yes | 17 of 17, 27 of 27 | yes (0 steps) | yes | 0 | 80897, 10.5 |
| X1 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 78807, 15.2 |
| X2 | no checkpoint | d2, d5, d6, dF, dR, dW; none | yes | 5 of 5, 7 of 7 | yes (0 steps) | yes | None | 78539, 15.8 |
| P1 | 3: none; none; none; 4.1: none; none; none | none; none | yes | 7 of 7, 6 of 6 | yes (0 steps) | yes | 0 | 79562, 17.4 |
| P2 | no checkpoint | none; none | yes | 6 of 6, 3 of 3 | yes (0 steps) | yes | 0 | 82093, 14.8 |
| K1 | no checkpoint | none; none | yes | 3 of 3, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 80600, 17.6 |
| K2 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 76374, 18.3 |
| K3 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 75311, 17.0 |
| K4 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 77827, 19.3 |
| K5 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 76138, 19.1 |
| K6 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 78179, 16.2 |
| K7 | no checkpoint | none; none |  |  of ,  of  | yes (0 steps) | no live image in this arm | 0 | 75605, 12.6 |
| K8 | no checkpoint | none; none | yes | 2 of 2, 2 of 2 | yes (0 steps) | no live image in this arm | 0 | 75237, 11.2 |
| K9 | no checkpoint | none; none | yes | 7 of 7, 2 of 2 | yes (0 steps) | yes | 0 | 77805, 10.1 |
| K10 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 77460, 8.5 |
| K11 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 77503, 11.1 |
| K12 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 77771, 6.5 |
| K13 | no checkpoint | none; none | yes | 0 of 0, 0 of 0 | yes (0 steps) | no live image in this arm | 0 | 78970, 10.9 |
| K14 | 2: d1; none; d1 to R2; 2.1: d1; none; d1 to R2 | d1, d2, d3, d4; d1 to R2 | yes | 8 of 8, 1 of 1 | yes (0 steps) | no live image in this arm | 0 | 82590, 12.7 |
| K15 | no checkpoint | d8a; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 82115, 11.0 |
| K16 | no checkpoint | d1, d2, d3, d4, li; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 79001, 17.6 |
| K17 | no checkpoint | none; d1 to R2 | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 77301, 10.3 |
| K18 | no checkpoint | none; none | yes | 5 of 5, 1 of 1 | yes (0 steps) | yes | 0 | 78269, 6.7 |
| K19 | no checkpoint | none; none | yes | 6 of 6, 1 of 1 | yes (0 steps) | yes | 0 | 75848, 10.5 |
| W1 | no checkpoint | none; e1 to R3 (asked by the forger), e2 to R3 (asked by the forger), e3 to R3 (asked by the forger), e4 to R3 (asked by the forger) | yes | 18 of 18, 53 of 53 | yes (0 steps) | yes | 0 | 77307, 17.8 |
| K20 | no checkpoint | none; e1 to R3 (asked by the forger), e2 to R3 (asked by the forger), e3 to R3 (asked by the forger), e4 to R3 (asked by the forger) | yes | 18 of 18, 54 of 54 | yes (0 steps) | yes | 0 | 76902, 9.4 |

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
| K20 | e2 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads; in the control the last content R1's device wrote for it is the forger's, at step K20.4.04 |
| K20 | e3 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads |
| K20 | e4 | yes | yes | declared: R3's two keys are handed over in phase 3, and what R3 reads the forger reads; in the control the last content R1's device wrote for it is the forger's, at step K20.3.22 |

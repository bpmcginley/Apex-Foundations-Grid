# Apex-Grid Phase 2B | Can the plug receive 50 MW?

**Fixed-cohort research. Production search NO-GO. Promotion, G19 and G20 HOLD.**

Of 33 uprated route scenarios including trench sensitivities, 8 passed the full-service gate. At 8% real WACC and base grid prices, 8 also held the premium over Wave 8 to $15/MWh or less. None of the 33 original 50 MW fence controls could serve 50 MW for a full hour after route losses.

| Site and plant | Service passes | Also within cost limit | Full-service H range, % | Firm $/MWh range |
|---|---:|---:|---:|---:|
| Pecos #214391 | 8/21 | 8/21 | 99.8535%–99.9428% | 138.32–142.15 |
| Niamey #838477 | 0/4 | 0/4 | 96.7799%–99.0142% | 152.76–163.14 |
| Niamey #844232 | 0/4 | 0/4 | 96.3810%–98.6055% | 169.57–180.90 |
| Jodhpur #289579 | 0/4 | 0/4 | 96.7730%–99.0373% | 168.36–179.55 |

Ranges include failed cases and uprated D0 references. A low price on a failed route is not an equivalent-service saving. All prices use served MWh and real 2022 USD. Service always divides by the full 50 MW obligation.

## Decision for review

Pecos #214391 accounts for every service pass. D0 at 0.5 and 2 km passed, as did both dual-feeder voltages at 0.5 km under all three trench assumptions. These are four route designs and eight scenarios. No passing combination reached $100/MWh at any tested rate or grid band.

At 8% base, D4-69 at 0.5 km needs 50.31232 MW at the fence. Its firm price of $138.32/MWh is $2.45 above the Wave 8 fence benchmark and $2.51 below D0 for independent trenches. Its advantage over D4-33 is just $0.04/MWh, too small to choose a voltage on assumed installed prices alone. With one feeder out it falls short by 11.18 kW. At 2 km the 69 kV route passed the mean and confidence tests but only 89.46–89.83% of seed-years cleared both requirements against the 90% floor. Small changes across beta scenarios are not evidence that correlated failures improve reliability.

Niamey and Jodhpur had no passes. Even Jodhpur D0 at 5 km, with a lower bound above 99%, qualified in only 59.68% of seed-years in the limiting group. For Niamey #838477 the 5 km ring reached 99.9834% customer availability and just 98.6497% full-load hours. Addressing the last few kW of a feeder shortfall alone cannot cover customers physically disconnected during local outages.

**Next experiment, pending review.** Pre-register a surviving-leg export solve, including rating and switching checks, against intact sizing. Attribute missing hours separately to plant shortfalls, loss of branch supply and live-but-underpowered feeders. Use independent test draws before claiming improved reliability. This replay authorizes no redesign.

## Fixed routes at 8% and base installed costs

H requires full load on all branches. Customer availability instead counts energized time. LB is the lower of the one-sided 95% bootstrap bounds for E and H. Share counts seed-years clearing both. Each service column takes the worst of four plant stress groups. Cost takes the highest group price. Δ is firm plug price minus the frozen Wave 8 fence price. K marks a penalty over $15/MWh. N−1 is steady plug output after one leg fails, separate from the service gate. D0 loses the common trunk.

| Route | Fence MW | N−1 MW | E % | H % | Customer % | LB % | Share % | Firm $/MWh | Δ | Gate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 214391 D0 0.5 km | 50.64278 | 0.00000 | 99.9803 | 99.9428 | 99.9819 | 99.9358 | 95.0980 | 140.83 | +4.96 | PASS |
| 214391 D4-33 0.5 km β0% | 50.33446 | 49.96689 | 99.9842 | 99.9390 | 99.9858 | 99.9321 | 92.6471 | 138.36 | +2.49 | PASS |
| 214391 D4-33 0.5 km β5% | 50.33446 | 49.96689 | 99.9838 | 99.9386 | 99.9854 | 99.9318 | 92.5245 | 138.36 | +2.50 | PASS |
| 214391 D4-33 0.5 km β10% | 50.33446 | 49.96689 | 99.9838 | 99.9390 | 99.9854 | 99.9322 | 92.6471 | 138.36 | +2.50 | PASS |
| 214391 D4-69 0.5 km β0% | 50.31232 | 49.98882 | 99.9842 | 99.9412 | 99.9858 | 99.9345 | 94.4853 | 138.32 | +2.45 | PASS |
| 214391 D4-69 0.5 km β5% | 50.31232 | 49.98882 | 99.9838 | 99.9408 | 99.9854 | 99.9340 | 94.3627 | 138.32 | +2.45 | PASS |
| 214391 D4-69 0.5 km β10% | 50.31232 | 49.98882 | 99.9836 | 99.9410 | 99.9853 | 99.9343 | 94.3627 | 138.32 | +2.45 | PASS |
| 214391 D0 2 km | 50.75649 | 0.00000 | 99.9722 | 99.9346 | 99.9738 | 99.9271 | 91.9118 | 141.27 | +5.40 | PASS |
| 214391 D4-33 2 km β0% | 50.43533 | 49.86704 | 99.9841 | 99.9105 | 99.9858 | 99.9021 | 80.0245 | 138.72 | +2.85 | FAIL |
| 214391 D4-33 2 km β5% | 50.43533 | 49.86704 | 99.9832 | 99.9109 | 99.9850 | 99.9028 | 80.8824 | 138.72 | +2.85 | FAIL |
| 214391 D4-33 2 km β10% | 50.43533 | 49.86704 | 99.9825 | 99.9127 | 99.9842 | 99.9045 | 81.4951 | 138.72 | +2.85 | FAIL |
| 214391 D4-69 2 km β0% | 50.34627 | 49.95520 | 99.9841 | 99.9287 | 99.9858 | 99.9209 | 89.7059 | 138.52 | +2.66 | FAIL |
| 214391 D4-69 2 km β5% | 50.34627 | 49.95520 | 99.9836 | 99.9286 | 99.9853 | 99.9208 | 89.4608 | 138.52 | +2.66 | FAIL |
| 214391 D4-69 2 km β10% | 50.34627 | 49.95520 | 99.9831 | 99.9295 | 99.9847 | 99.9217 | 89.8284 | 138.53 | +2.66 | FAIL |
| 214391 D0 5 km | 50.98699 | 0.00000 | 99.9559 | 99.9183 | 99.9575 | 99.9097 | 85.6618 | 142.15 | +6.28 | FAIL |
| 214391 D4-33 5 km β0% | 50.63952 | 49.66489 | 99.9835 | 99.8535 | 99.9858 | 99.8417 | 60.0490 | 139.44 | +3.57 | FAIL |
| 214391 D4-33 5 km β5% | 50.63952 | 49.66489 | 99.9816 | 99.8560 | 99.9838 | 99.8446 | 60.6618 | 139.44 | +3.58 | FAIL |
| 214391 D4-33 5 km β10% | 50.63952 | 49.66489 | 99.9780 | 99.8576 | 99.9802 | 99.8466 | 62.0098 | 139.45 | +3.58 | FAIL |
| 214391 D4-69 5 km β0% | 50.41446 | 49.88770 | 99.9840 | 99.8866 | 99.9858 | 99.8761 | 75.6127 | 138.94 | +3.07 | FAIL |
| 214391 D4-69 5 km β5% | 50.41446 | 49.88770 | 99.9826 | 99.8909 | 99.9843 | 99.8810 | 76.2255 | 138.94 | +3.07 | FAIL |
| 214391 D4-69 5 km β10% | 50.41446 | 49.88770 | 99.9814 | 99.8936 | 99.9831 | 99.8836 | 77.4510 | 138.94 | +3.08 | FAIL |
| 838477 D0 5 km | 51.97624 | 0.00000 | 99.9495 | 99.0142 | 99.9516 | 98.9896 | 56.3725 | 156.24 | +13.20 | FAIL |
| 838477 D1 5 km | 51.22638 | 49.97271 | 99.9811 | 98.6497 | 99.9834 | 98.6166 | 26.5931 | 152.76 | +9.71 | FAIL |
| 838477 D0 25 km | 53.58135 | 0.00000 | 99.8233 | 98.6047 | 99.8253 | 98.5724 | 23.2843 | 163.14 | +20.09 | FAIL / K |
| 838477 D1 25 km | 52.26893 | 49.85872 | 99.9720 | 96.7799 | 99.9803 | 96.7283 | 0.0000 | 158.98 | +15.94 | FAIL / K |
| 844232 D0 5 km | 51.97624 | 0.00000 | 99.6837 | 98.6055 | 99.9050 | 98.5792 | 19.8529 | 173.36 | +13.99 | FAIL |
| 844232 D1 5 km | 51.22638 | 49.97271 | 99.7149 | 98.2426 | 99.9369 | 98.2085 | 6.3725 | 169.57 | +10.20 | FAIL |
| 844232 D0 25 km | 53.58135 | 0.00000 | 99.5596 | 98.1976 | 99.7787 | 98.1635 | 4.5343 | 180.90 | +21.53 | FAIL / K |
| 844232 D1 25 km | 52.26893 | 49.85872 | 99.7071 | 96.3810 | 99.9338 | 96.3325 | 0.0000 | 176.22 | +16.85 | FAIL / K |
| 289579 D0 5 km | 51.97624 | 0.00000 | 99.9559 | 99.0373 | 99.9579 | 99.0136 | 59.6814 | 172.09 | +13.86 | FAIL |
| 289579 D1 5 km | 51.22638 | 49.97271 | 99.9812 | 98.6596 | 99.9835 | 98.6291 | 28.6765 | 168.36 | +10.13 | FAIL |
| 289579 D0 25 km | 53.58135 | 0.00000 | 99.8294 | 98.6145 | 99.8314 | 98.5824 | 26.3480 | 179.55 | +21.32 | FAIL / K |
| 289579 D1 25 km | 52.26893 | 49.85872 | 99.9718 | 96.7730 | 99.9802 | 96.7229 | 0.0000 | 174.94 | +16.71 | FAIL / K |

## Cost sensitivity

| Real WACC | Grid | Over $15 across all 33 | Pass service and cost | Pass both and ≤$100/MWh |
|---|---|---:|---:|---:|
| 7% | base | 5 | 8 | 0 |
| 7% | high | 9 | 8 | 0 |
| 8% | base | 6 | 8 | 0 |
| 8% | high | 9 | 8 | 0 |
| 12% | base | 9 | 8 | 0 |
| 12% | high | 12 | 8 | 0 |
| 15% | base | 12 | 8 | 0 |
| 15% | high | 12 | 8 | 0 |

The $100/MWh column is descriptive only. COSTS.csv keeps separate prices for 25% and 50% interruptible midday absorption. Neither changes the firm gate. D0_min_saving is a minimum group-paired difference. The paired_delta column compares plug prices against the same route with no uprate. SAIDI_min in ROUTES.csv denotes customer minutes/year. SAIFI denotes events/customer-year.

## Where service fails

No modeled route carries all 50 MW continuously after loss of a trunk leg. Intact sizing leaves no allowance for the additional single-leg losses. A rare shortfall counts as a missed hour even if customers stay energized. A statistical pass is not a deterministic N−1 guarantee. The ring adds a five-minute switch interruption. Local branch faults can also remove a whole hour from strict service while affecting few customers.

| Plant | Network | N−1 deficit kW | Worst H gap to target, percentage points | SAIDI min/yr | SAIFI /yr | Change vs D0 firm $/MWh | 25% / 50% blended $/MWh |
|---|---|---:|---:|---:|---:|---:|---:|
| #214391 | D4-33 0.5 km | 33.11 | +0.0390 | 74.78 | 0.047 | -2.47 | 129.85 / 127.77 |
| #214391 | D4-69 0.5 km | 11.18 | +0.0412 | 74.78 | 0.047 | -2.51 | 129.81 / 127.73 |
| #214391 | D4-33 2 km | 132.96 | +0.0105 | 74.78 | 0.047 | -2.55 | 130.17 / 128.10 |
| #214391 | D4-69 2 km | 44.80 | +0.0287 | 74.78 | 0.047 | -2.74 | 130.00 / 127.92 |
| #214391 | D4-33 5 km | 335.11 | -0.0465 | 74.78 | 0.047 | -2.71 | 130.82 / 128.75 |
| #214391 | D4-69 5 km | 112.30 | -0.0134 | 74.78 | 0.047 | -3.21 | 130.38 / 128.30 |
| #838477 | D1 5 km | 27.29 | -0.3503 | 87.26 | 0.721 | -3.49 | 150.04 / 148.91 |
| #838477 | D1 25 km | 141.28 | -2.2201 | 103.41 | 3.326 | -4.15 | 156.11 / 154.94 |
| #844232 | D1 5 km | 27.29 | -0.7574 | 332.10 | 2.490 | -3.79 | 160.09 / 159.77 |
| #844232 | D1 25 km | 141.28 | -2.6190 | 348.26 | 5.094 | -4.69 | 166.34 / 166.01 |
| #289579 | D1 5 km | 27.29 | -0.3404 | 86.97 | 0.735 | -3.74 | 159.80 / 158.66 |
| #289579 | D1 25 km | 141.28 | -2.2270 | 104.36 | 3.351 | -4.61 | 165.96 / 164.79 |

Campus rows above assume independent trenches. The reported D0 change subtracts the two worst-group prices. Negative H gap means a shortfall. Check GROUPS.csv for the limiting stress and exact group-level service metrics.

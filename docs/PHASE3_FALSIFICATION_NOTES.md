# Phase 3 Exploratory Falsification Notes (Appendix)

**Status:** Exploratory desk study closed. **Production search: NO-GO. Promotion, G19, and G20: HOLD.**

Following the verified Phase 1 (Wave 8) and Phase 2/2B plant-to-plug releases, an internal Phase 3 exploratory campaign tested 16 hardware and control hypotheses under SHA-256 locks (`987/987` review files and `18/18` supplement files hashed). None of the 16 exploratory branches are promoted into the public `Apex-Grid` release or cleared for pilot deployment.

## 1. Internally Reviewed Hardware & Concept Kills (9 of 16)

Publishing negative results prevents wasted engineering effort on concepts that failed under frozen assumptions:

| Branch | Hypothesis | Decision | Falsification Reason |
| :--- | :--- | :--- | :--- |
| **P3.0** (`bus01+transfer01`) | Isolation alone closes all-in cost | `KILL` | Fixed bill remains above target at Pecos frozen capacities. |
| **P3.1** (`aux01+auxval01`) | Shared bidirectional cabinets save installed cost | `KILL` | Shared protected path costs more than central baseline. |
| **P3.2** (`cycle01+foil01+cval01` / `fval01`) | Adaptive recuperator advantage | `KILL` | Conventional resized/fixed foils beat or tie adaptive on all 3 seeds across 48 synthetic stress scenarios (`external_0.2` `10/48` vs. adaptive `5–7/48`). |
| **P3.2** (`graph01+gval01`) | Recursive dry cooler beats guided control | `KILL` | Lower-cost fixed guide outperforms at equal budget. |
| **P3.3** (`hd01`) | Cold sink preserves output under persistent heat | `KILL` | Hot nights exhaust capacity; requires independent rejection path. |
| **P3.4** (`simp01+tm01+ic01`) | Shared compressor trim or reheat deletion qualifies | `KILL` | Drive costs and choke conditions fail screening. |
| **P3.5** (`sg01+sgval01`) | Shaft-assisted particle lift beats separate drive | `KILL` | Tested in clean weather only; fails once solar auxiliary control and circular start credits are removed. |
| **P3.5** (`as01+ax01`) | Shared wind storage in tower steel | `KILL` | A lossless estimate falls below \$100/MWh (\$97.92/MWh) only under single-site `tier=0.99`, `mult=1.0`. It still needs extra containment and counts the power equipment as free. `standalone` (\$104.02/MWh) and `tier=0.999` (\$105.13/MWh) exceed the target. This does not reject wind or air storage in general. |
| **P3.5** (`ze01`) | Hybrid wind electric and thermal charging closes target | `KILL` | Optimistic envelope already exceeds budget. |

## 2. Narrow Dispatch & Switching Cleanups (`PASS_LOCAL`, 2 of 16)

- **P3.0 Rack-Level Allocation (`stock01+rep01+lp01`):** Resolved a dispatch-command artifact (tested on case `#214391`) where isolated racks rejected an impossible station-level command. Fixing command feasibility need not change true site service availability (`H`).
- **P3.4 Fewer Switch Paths (`sp01+rl01`):** Graph matching retained independence with fewer switches, but minimum-edge graphs still disturb healthy streams and remain untested for synchronization and common-mode faults.

## 3. Why the Remaining 5 Branches Stay on `HOLD`

Five Phase 3 branches (`sk01` cabinet-headroom charging, `bank01` shared solid-storage insulation, `tc01` selective bus transfer, `rec01` stranded-heat converter, and `sl01` obligatory high-pressure water flow) remain **excluded** from public performance claims because internal audit identified unresolved boundary leaks: unpaid auxiliary hours and unresolved marginal fuel efficiency in `sk01`, unpriced thermal start/restart cycling, zero-compressor-duty artifacts, or reliance on synthetic stress rather than blind multi-year physical holdouts.

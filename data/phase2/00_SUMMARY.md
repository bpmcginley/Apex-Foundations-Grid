# Apex-Grid Phase 2 | Plant-to-plug sweep

**Full sweep completed. Research only. Production search NO-GO. Promotion, G19 and G20 HOLD.**

**50 MW at the plug** — 0 eligible plant-route combinations cleared service and electrical gates. 0 paired economic cases passed. The maximum worst-group fraction of hours at full load was 0.0000%.

The frozen plant export is capped at 50 MW before positive network losses. A shortfall in every hour does not imply a blackout. The strongest eligible route by worst-group mean energy, #214391 D4-69 0.5 km at pecos_texas, still delivered 99.3662% of energy. That is 49.683 MW on a mean-equivalent basis. A 50 MW plant cannot produce 50 MW at the far side of a lossy feeder under this dispatch.

**47.5 MW sensitivity** — 18 eligible non-reference routes met both service and electrical screens. 0 cost scenarios passed the paired $10/MWh gate. These are alternative assumptions about the same plants. They do not establish 50 MW service.

## Test scope

22 Wave 8 FIRM picks and one nonqualifying Lodwar comparator. Niamey, Jodhpur and Lodwar use the 99% gate. Pecos and Gila Bend use 99.9%. The grid target depends on market, even when the original plant came from another tier. Badajoz had no qualifying picks. All four 2020–2023 years were paired with 204 plant draws and 204 independent grid draws, one-to-one. Four plant groups use nominal or hot weather and 5% or 8% engine outages. Groups and financial cases reuse the same underlying paths.

181,152 paired paths, 6,351,913,728 hourly network intervals, 222 plant-route combinations and 10,656 financial cases. The cgroup worker took 697.5 s and peaked at 268,611,584 B with zero scoped swap.

## Decision counts by contract

| Delivery | D0 reference | Lodwar only | Electrical rejection | Service rejection | Invalid pair | Savings rejection | Pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50 MW | 1656 | 216 | 288 | 3168 | 0 | 0 | 0 |
| 47.5 MW | 1656 | 216 | 288 | 2736 | 0 | 432 | 0 |

Each count includes anchor targets of 0%, 25% and 50%, base and high network costs, and WACC of 7%, 8%, 12% and 15%. Decisions are mutually exclusive in the order shown. D0 always has reference status. Inspect its own service before interpreting a price delta. The $100/MWh mission is separate from these paired gates.

## Site diagnostics at 47.5 MW

Best eligible non-reference route by worst-group one-sided reliability lower bound. Lodwar is shown for diagnosis only. Price uses the most expensive of the four groups with 8% WACC, base grid costs and zero productive demand. Savings use the smallest paired difference across groups. Rows that miss service have diagnostic prices only.

| Site | Plant and route | E min mean | H min mean | Lower bound | Worst seed-year H | $/MWh | Saved vs D0 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| niamey_niger | #838477 D1 5 km | 99.9824% | 99.0211% | 98.9963% | 96.4726% | 157.34 | +1.56 | KILL_SERVICE |
| jodhpur_india | #289579 D1 5 km | 99.9825% | 99.0438% | 99.0182% | 96.0845% | 173.33 | +1.56 | KILL_SERVICE |
| lodwar_kenya | #160220 D1 5 km | 99.6447% | 98.5279% | 98.4934% | 96.4367% | 139.26 | +1.56 | NEAR_FIRM_ONLY |
| pecos_texas | #214391 D4-33 0.5 km | 99.9858% | 99.9858% | 99.9797% | 98.2192% | 144.27 | +1.76 | KILL_SAVINGS |
| gila_bend_arizona | #230532 D4-69 0.5 km | 99.9631% | 99.8464% | 99.8376% | 97.9338% | 144.18 | +1.75 | KILL_SERVICE |

## Distribution comparison at 47.5 MW

Each route below is a plant, architecture and distance. Counts exclude Lodwar. Extra financial cases per route do not increase the number of independent designs. Best savings use 8% WACC and base distribution prices among electrically valid, service-qualified routes. The last column also requires the paired D0 to satisfy service.

| Design | Routes | Electrical OK | Also service OK | $10 passes across all cases | Best saved, no anchor | Best saved, any target | Best saved, service-matched D0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D0 | 66 | 66 | 6 | 0 | — | — | — |
| D1 | 12 | 8 | 0 | 0 | — | — | — |
| D2 | 12 | 4 | 0 | 0 | — | — | — |
| D3 | 12 | 12 | 0 | 0 | — | — | — |
| D4-33 | 54 | 54 | 9 | 0 | +1.92 | +1.92 | +1.82 |
| D4-69 | 54 | 54 | 9 | 0 | +1.84 | +1.84 | +1.78 |

All 18 service-qualified alternatives at 47.5 MW came from three Pecos plants, #483951, #214391 and #638707. Across 432 financial cases the lowest worst-group delivered cost was $122.44/MWh for #214391 D4-33 0.5 km at 7% WACC, base grid price and 50.0000% anchor target. This is a blended price. The largest minimum saving was $4.80/MWh for #638707 D4-33 5 km, high grid cost and 15% WACC. These are different financial scenarios.

Jodhpur illustrates why averages alone can mislead. At 47.5 MW, #289579 D1 5 km passed the mean and lower-bound tests. Only 58.70% of seed-years in its weakest group cleared both service measures, short of the 90% requirement. For Niamey #838477 D1 5 km the corresponding share was 56.13%. A partial loss on any branch counts as a failed full-load hour. Review this system-wide metric against customer-level reliability before redesigning protection.

## The productive-load effect

For each market, take the lowest worst-group price among service-qualified non-reference routes at 47.5 MW, 8% WACC, base grid cost and zero uptake. Hold that route fixed. Each subsequent column shows blended price at the indicated diversion target. Electricity delivered to interruptible equipment never counts toward firm E or H.

| Site | Plant and route | 0% | 25% | 50% | 50% paired gate |
|---|---|---:|---:|---:|---|
| niamey_niger | No qualifying route | — | — | — | — |
| jodhpur_india | No qualifying route | — | — | — | — |
| lodwar_kenya | No qualifying route | — | — | — | — |
| pecos_texas | #214391 D4-33 0.5 km | 144.27 | 134.98 | 132.69 | KILL_SAVINGS |
| gila_bend_arizona | No qualifying route | — | — | — | — |

## What warrants a new test

First solve the minimum export required for 50 MW at each valid plug, then recalculate chronological dispatch and bill the power, energy, redundancy and bus upgrades that would supply it. Include a no-uprate paired control. A smaller service contract or additional interruptible sales cannot substitute for firm power.

Voltage, ampacity and trunk N−1 are reported separately. N−1 is a diagnostic, not a standalone pass condition in the frozen decision code. D3 inherits an equal split of one plant trace. D4 assumes independent A/B feeder paths. Meter population, routes, protection, productive demand, and most distribution costs are screening assumptions. Prices do not represent approved tariffs. Prior holdout results have already been viewed. An independently selected validation set is needed before future design claims.

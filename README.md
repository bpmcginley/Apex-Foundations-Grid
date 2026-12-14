# Apex-Foundations & Apex-Grid

[![DOI 10.5281/zenodo.25199523](https://zenodo.org/badge/DOI/10.5281/zenodo.25199523.svg)](https://doi.org/10.5281/zenodo.25199523)

**What does it take to deliver 50 MW at the customer meter?** A generator exporting exactly 50 MW cannot cover line and transformer losses. Increasing plant capacity solved that problem on intact feeders. It left a second question open — can a single surviving feeder still meet demand?

[Explore the results](https://bpmcginley.github.io/Apex-Foundations-Grid/) · [Methods](data/phase2b/METHODS.md) · [Engineering extensions](docs/HPC_SCALE_UP_GUIDE.md) · [Phase 3 falsification notes](docs/PHASE3_FALSIFICATION_NOTES.md) · [Citation](CITATION.cff)

Download this release and open **docs/index.html** in a browser. The explorer works offline without a server. [View the explorer source](docs/index.html).

## What passed

**8 of 33 uprated scenarios passed**, all in Pecos. They represent four distinct routes because the dual feeders were tested under three trench assumptions. None of the service passes cleared $100/MWh in any tested cost case. No simulated route maintained the full contract after a trunk failure.

| Site and plant | Route | Fence MW | Full-load hours | Customer availability | Firm USD/MWh | Blended USD/MWh | Service |
|---|---|---:|---:|---:|---:|---:|---|
| Pecos #214391 | D4-69 0.5 km | 50.31232 | 99.9412% | 99.9858% | 138.32 | 127.73 | PASS |
| Niamey #838477 | D1 5 km | 51.22638 | 98.6497% | 99.9834% | 152.76 | 148.91 | FAIL |
| Jodhpur #289579 | D1 5 km | 51.22638 | 98.6596% | 99.9835% | 168.36 | 158.66 | FAIL |
| Niamey #844232 | D1 5 km | 51.22638 | 98.2426% | 99.9369% | 169.57 | 159.77 | FAIL |

The table shows selected routes at 8% real weighted average cost of capital (WACC), base grid costs, 2022 USD and independent campus feeders. Blended prices assume a 50% diversion target for eligible midday spill, subject to available capacity and losses. Flexible loads do not improve the firm score. A failed route's price cannot establish savings at equivalent service.

- **Pecos.** The dual 69 kV, 0.5 km route costs 138.32 USD/MWh, 2.45 above the plant fence and 2.51 below the conventional D0 reference. With one leg unavailable, predicted output drops to 49.98882 MW. That leaves 11.18 kW uncovered.
- **Niamey.** On the 5 km ring, plant #838477 keeps customers energized for 99.9834% of the time on average. All customers simultaneously receive the full contracted load in 98.6497% of hours. Those measures answer different questions.
- **Jodhpur.** The conventional 5 km route met the mean and lower-bound tests. Only 59.68% of seed-years in its limiting group met both targets. The requirement is 90%.

[All route decisions](data/phase2b/00_SUMMARY.md) · [Campus briefing](outreach/TEARSHEET_AI_DATA_CENTERS.md) · [City briefing](outreach/TEARSHEET_DEVELOPING_CITIES_DFI.md)

## Where the evidence starts and ends

Apex-Foundations explored generation, storage and backup architectures across Waves 1–8. Earlier work screened wind, geothermal, solar storage, thermal conversion, fuel logistics and redundancy. This release starts its quantitative evidence at Wave 8. It does not reproduce the earlier searches or claim those technologies are universally infeasible.

| Stage | Evidence | What to check |
|---|---|---|
| [Wave 8](data/wave8/WAVE8_SUMMARY.md) | 312 committed rows, 156 firm-screen selections, 22 qualifying | In MIX T2 ultra15, 6/6 passed the reference fault test and 2/6 passed the full firm screen. At 10% common bus exposure, 5/6 passed the fault test alone. |
| [Phase 2](data/phase2/00_SUMMARY.md) | 444 contract rows | 0/222 at 50 MW had any full-load hours in their limiting group. The other 222 rows use a separate 47.5 MW sensitivity. |
| [Phase 2B](data/phase2b/00_SUMMARY.md) | 33 scenarios paired with 33 unmodified controls | The export solver covers intact network losses. None of the original controls achieved a full-load hour. |

**What about other networks?** For the original 50 MW contract, electrically valid D2 direct-current routes delivered 88.38–88.64% of energy in their limiting groups. D3 cellular designs had minimum paired savings ranging from -13.89 to 8.33 USD/MWh versus D0. This comparison uses qualifying plants, 8% WACC, base costs and no anchor. Neither architecture met the service requirement.

The Phase 2B replay uses **2020–2023** weather seen previously, 204 paired draws and 4 stress groups. Only the grid draws are fresh. The 53,856 four-year paths yield 215,424 annual records. Paired paths share weather and fault streams. They are not independent climate years.

Each stress group must meet the target on mean energy and full-load hours, their one-sided 95% lower bounds, and at least 90% of seed-years. The target is 99.9% for the campus and 99% for cities. The separate price test flags a firm premium above $15/MWh versus the same plant at the fence. The 0 L/MWh continuous site water constraint is a model assumption. Construction and supply-chain water are outside it.

## Cite the archived release

McGinley, B. (2026). *Apex-Foundations & Apex-Grid: Modeling 50 MW delivery from plant to plug* (Version 1.1.0) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25199523

For the exact files cited above, use the [verified release ZIP](https://github.com/bpmcginley/Apex-Foundations-Grid/releases/download/v1.1.0/Apex_Foundations_Grid_v1.1.0_Public.zip). The live explorer includes subsequent presentation fixes.

## Reproduce the public checks

On Linux with Python 3.12, a C compiler available as cc and the pinned NumPy dependency, run from the extracted root.

~~~sh
python3 -IB smoke.py
~~~

To install the dependency in a fresh environment first, run the following.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
~~~

The smoke test verifies the manifest, exercises the Wave 8 dispatch kernel on synthetic traces, solves the feeders, recomputes the 528 Phase 2B bills and checks both explorer payloads. It compiles the C probe in a temporary directory. No network or original research workspace is required after installation.

The archive contains summary evidence, model functions and portable tests. Replaying the original hourly search, regenerating confidence intervals or confirming local equipment quotes requires additional inputs. For the exact file mapping and limitations see [Reproduction notes](REPRODUCTION.md).

**Research only.** Production search NO-GO. Promotion, G19 and G20 HOLD. These are screening results with assumed costs, failure rates and proportional equipment sizes. They do not establish construction readiness or utility service guarantees.

[MIT software](LICENSE) · [Documentation and data terms](LICENSE-DATA.md)

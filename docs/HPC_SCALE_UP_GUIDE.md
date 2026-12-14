# Scaling the plant-to-plug experiment

## First reproduce the decision

Run the public smoke test before allocating a cluster. It rebuilds aggregate prices and compares the offline explorer with the tables. The released summaries do not contain hourly weather, random event histories or all inputs for a new dispatch campaign.

At Pecos the 69 kV dual feeder falls 11.18 kW short on a single surviving leg at 0.5 km and 44.80 kW short at 2 km. Across the trench assumptions the longer route attains 89.46–89.83% qualifying seed-years against a 90% floor. The 0.5 km statistical pass is consistent with this contingency failure.

## Pre-register a surviving-leg experiment

- Freeze plant identities, assumptions, customer partitions, site hours and independent fault streams. Pair the original intact sizing with a second root solve using single-leg losses. Require 50 MW received, the same ampacity limits and voltage drop no greater than 5%. Verify the lower-current root with the independent solver.
- Reprice the entire plant and any switchgear change. Keep the $15/MWh premium test separate from the full-service gate. Do not count productive demand as firm service.
- Report time without branch supply, plant deficit and energized-but-underpowered feeders separately. Record overlapping causes explicitly. Reject the claim of deterministic N−1 coverage if any surviving path falls short. Passing the electrical screen alone does not establish annual reliability.

## Shard without changing chronology

Use scheduler arrays keyed by site, committed plant, route and an immutable block of seeds. Assign both arms to the same task. Preserve all years in order for state of charge, repairs and interruption counts. Pin the weather, code, compiler, costs and seed ledger. Log peak memory and wall time per shard. A small pilot should measure scheduler overhead and input bandwidth before sizing the next allocation.

The reference design used 204 draws per stress group. Merge once by the full key and reject duplicates, gaps and unmatched arms. Bootstrap by seed, retaining all years of each draw. Recompute the 95% lower bounds on the merged arrays. Never average confidence bounds across shards.

## Before drawing engineering conclusions

Use independently selected multi-year local measurements, three-phase unbalanced power flow and real protective-device timing. Test discrete plant increments and repriced feeders against the proportional model. Publish measured throughput and uncertainty with the new inputs. No cluster speedup, hardware budget or future result is assumed here.

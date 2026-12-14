# Pecos | What one feeder outage costs

**A short dual feeder passed the statistical campus screen. It still missed the full load during a single-leg outage.** Plant #214391 serves a modeled 50 MW contract. Results below assume independent paths, base installed prices and real 2022 USD.

| Route at 0.5 km | Required export MW | Energy % | Full hours % | Minutes/customer-year | Firm USD/MWh at 7 / 8 / 12 / 15% WACC | Blended at 8% |
|---|---:|---:|---:|---:|---:|---:|
| D4-69 | 50.31232 | 99.9842 | 99.9412 | 74.8 | 127.63 / 138.32 / 185.75 / 225.46 | 127.73 |
| D4-33 | 50.33446 | 99.9842 | 99.9390 | 74.8 | 127.67 / 138.36 / 185.80 / 225.53 | 127.77 |
| D0 | 50.64278 | 99.9803 | 99.9428 | 94.9 | 129.94 / 140.83 / 189.16 / 229.63 | 130.03 |

The blended column targets 50% of eligible midday spill for interruptible work. At 8% the D4-69 price changes from 138.32 to 127.73 USD/MWh. The difference of 10.59 USD/MWh comes from spreading costs across more delivered energy. This does not lower the reliability requirement for the firm workload.

## Common faults and service

At 0.5 km both dual-feeder routes pass at 0%, 5% and 10% trench common-cause assumptions. On D4-69, moving from independent faults to 10% common exposure changes full-load hours from 99.9412% to 99.9410%. The latter case qualifies in 94.36% of seed-years. The campus gate requires 99.9% energy and hours and at least 90% of seed-years meeting both, with confidence checks.

## What to verify before procurement

The 69 kV route costs 2.51 USD/MWh less than D0 at 8%, but the price difference between the dual-feeder voltages is only 0.04 USD/MWh. A surviving 69 kV leg delivers 49.98882 MW at the modeled export limit. Verify the 11.18 kW shortfall, switching behavior, UPS design, equipment ratings and local costs before selecting a feeder. The study grants no UPS storage credit.

[All assumptions](../data/phase2b/METHODS.md) · [Scenario tables](../data/phase2b/00_SUMMARY.md) · Research only

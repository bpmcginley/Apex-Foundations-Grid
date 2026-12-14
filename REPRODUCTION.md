# Reproducing this release

The tables are fixed outputs. The public package contains the economic and network models, selected Wave 8 dispatch functions and tests. It excludes the optimizer, raw weather, hourly event histories and site-specific build files.

## Table keys

- Wave 8 **FINALISTS.csv** includes both economic and firm selections. Join on the complete cell plus plant ID. **FIRM_SCREEN.csv** uses the cell without its final selection suffix. Its firm field is the joint outcome. **FAULT_SENSITIVITY.csv** contains separate fault scenarios. The reference bus assumption is 0.05. MIX is a tracker arm with low-specific-power wind allowed. FIX uses fixed tilt and SAT uses a tracker. The ultra15 label describes a fuel-share limit. T1 and T2 designate 99% and 99.9% service targets. See [the original screen](data/wave8/WAVE8_SUMMARY.md).
- Phase 2 uses site, plant, design, km and contract_MW. The original ECONOMICS and SERVICE tables are published as COSTS and GROUPS, respectively, without changes to their contents. Include the anchor, stress group or financial scenario where applicable. Negative savings mean the alternative costs more than its reference.
- Phase 2B uses site, id, design, km, beta and arm. Join the **ROUTES** row to **GROUPS** by these keys and add group for stress-level analysis. Add wacc_pct and grid_case to identify each **COSTS** row. Control means original export. Uprated means proportional scaling to compensate intact losses. Beta is a grid trench parameter here, separate from the plant bus parameter. SAIDI_min is in minutes, not a minimum. N1_MW is steady delivery after a feeder loss. See [the full methods](data/phase2b/METHODS.md).
- The explorer represents E, H, energized, avail, share, target and lb95 as percentages. The CSVs use fractions. Beta remains a fraction in both files. The explorer keeps full source precision until display. Firm, b25 and b50 refer to prices in USD/MWh. Blended cases include a spur and additional delivered energy. D0 savings in the cost file are the minimum paired group difference. Subtracting separately displayed worst prices can give a different result.

## What the tests establish

The public adapter reads the four committed genomes and their fence prices directly from FINALISTS. It builds the original C probe locally. Synthetic weather and outages drive the chronological energy-balance test. This fixture does not estimate site performance. The original machine-specific file-denial checks are excluded. The partition guard and standing research flags remain tested.

The reconciliation uses Phase 2 GROUPS variable_USD for the same plant and stress group, applies the export multiplier and annualizes installed equipment and renewals. Phase 2B GROUPS supplies delivered energy, anchor energy and the published lower bounds. The script independently evaluates the gate using those summaries. It cannot re-bootstrap missing individual seed histories. Dispatch is hourly, with fixed real-power equivalents and assumed outage distributions. No reactive-power study, utility outage filing or field acceptance test is implied.

Use the smoke command in the README to test a clean checkout. The scripts read the local release and build a temporary shared library. The only Python dependency is NumPy. The explorer opens directly from a file or from a Pages site rooted at docs. The repository contains calculated summaries only. The original research outputs used NASA POWER weather products. See [NASA POWER](https://power.larc.nasa.gov/) for product provenance and limitations.

## File integrity

SHA256SUMS.txt covers regular release files other than the manifest itself. Preserve the original line endings. A new revision needs a newly generated manifest. To independently check a downloaded copy on Linux, run the following from the repository root.

~~~sh
sha256sum -c SHA256SUMS.txt
~~~

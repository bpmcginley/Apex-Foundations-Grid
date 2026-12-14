# Apex-Grid methods and cost register

[S] means a value transcribed from an identifiable source, including the frozen research baseline. [A] means an explicit engineering or economic assumption, including transfers between sites, cost years or equipment classes. All new installed-price inputs are scenarios in real 2022 USD. No supplier bid, local tariff or independent cost validation is implied.

## Cost register

[S] The [Kenya and Benin planning study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11848453/) models $125/household connection and $3,500/transformer. [A] Retain the combined $125 service point as a scenario, splitting it into $85 service and $40 meter. Use a higher installed pole transformer package for a 125 kVA equivalent, including local protection and mounting. The $3,500 comparator is excluded from the bill. Operating country, import burden and product rating remain unpriced uncertainties.

[A] All amounts in this table precede contingency. High equals 1.50 times base. Both receive 15% contingency once, including D3 incremental plant premium. Plant base prices stay unchanged. Lines exclude poles. Support count per circuit equals one plus the ceiling of length divided by span.

| Voltage | Line $/circuit-km base / high | Pole or structure $ base / high | Span m | R / X Ω/km | kA limit | Events per route km-year | MTTR h |
|---|---:|---:|---:|---:|---:|---:|---:|
|132 kV|175,000 / 262,500|18,000 / 27,000|250|.085 / .34|.85|.020|24|
|69 kV|85,000 / 127,500|7,500 / 11,250|160|.085 / .32|.85|.030|16|
|33 kV Al|32,000 / 48,000|2,200 / 3,300|100|.115 / .30|.65|.065|12|
|11 kV|18,000 / 27,000|1,500 / 2,250|80|.15 / .30|.50|.065|12|
|±20 kV DC|40,000 / 60,000|2,400 / 3,600|100|.115 / 0 per pole|.65|.065|12|
|400 V|9,000 / 13,500|650 / 975|40|.32 / .08|.25|.065|8|

| [A] Installed item | Base $ | High $ |
|---|---:|---:|
|132 kV station, each|3,500,000|5,250,000|
|Additional distribution bay|325,000|487,500|
|Auto-recloser|32,000|48,000|
|125 kVA transformer package|14,500|21,750|
|Meter|40|60|
|Service drop|85|127.50|
|DC conversion, per kW per end|165|247.50|
|Campus station and UPS interface per path|1,250,000|1,875,000|
|Productive-load step-down station|850,000|1,275,000|
|Productive-load meter|3,500|5,250|

[S] Wave 8 base plant ledger comes from the pinned cost_w8.py, engine.py, FINALISTS.csv and site JSONs. These are inherited screening assumptions. The public cost function reconstructs plant bills from the selected genomes. Plant includes internal buses and load feeders. Added bays begin downstream of the fence. Plant stays on base even in high **distribution** cases.

- Fixed / tracker PV costs $1,000 / $1,085 per kW AC plus $350 per extra kW DC and $18 / $21 per kW-year. Horizontal PV costs $1,000 and $18. Standard / low-specific-power wind costs $1,350 / $1,530 and $38 / $42 per kW-year.
- LFP costs $100/kWh divided by √0.85 plus $280/kW PCS. Deep storage costs $35/kWh divided by the square root of its RTE plus $650/kW. Firming costs $11M per 10 MW skid with $4/MWh gross variable expense and $30/MWh thermal fuel including starts and standby.
- Internal electrical capital has a $7.5M floor. $1.3M per Wave 8 bay with single / dual factors 1 / 1.37 plus $6,880/MVA at 0.95 power factor per bus. Annual fixed expense is 1.5% internal electrical, 2.5% LFP, PCS and skids, 2% deep reservoir and port. LFP energy replacement is 45% in year 15 plus 2% annually in years 1–29 except 15. Deep reservoir and port refresh is 35% in year 15.
- [A] Added grid O&M 2% of installed distribution including contingency. DC stations additionally refresh 35% of both converter costs in year 15. D3 adds 10% of installed Wave 8 plant before distribution multipliers. No generic plant price haircut. No avoided-cost revenue for spilled energy.
- Real WACC 7%, 8% DFI, 12%, 15% commercial. 30 years, CRF = w / (1 − (1+w)^−30). Follow Wave 8 construction financing on both capital totals. IDC factor is the weighted sum of (1+w)^t with weights .10/.20/.30/.25/.15 and years 1.8/1.4/1/.6/.2. Renewals use present value times CRF. Upfront cost per connection excludes financing, with both grid-only and total project values. Upkeep in cents/kWh is 0.1 times fixed maintenance plus annualized replacements divided by delivered MWh. Energy price includes annual capital with IDC, upkeep, fuel and variable cost. No lost energy in denominator. Zero delivery has no finite price.
- [A] Same price basis everywhere. Excludes customer appliances, mill or process CAPEX, land purchases, taxes, permitting, extra long-haul logistics, local tariffs, UPS battery runtime and downstream data-hall loads. No currency escalation or water credit.

## Circuit and demand definitions [A]

Five equal 10 MW service zones, 50,000 customer connections, 500 LV groups. Dense peri-urban, corridor and dispersed radii 5/25/60 km use 0.06/0.10/0.12 km equivalent LV runs per group. Lumped end loads are conservative for distributed taps. Campus has one UPS point. Cable lengths are assumptions pending route surveys.

* D0 has two HV stations, 2 + zone count bays. One common 132 kV link spans .75 radius. Per zone, four parallel 11 kV radials span .25 radius, increasing to 16 at 60 km to satisfy voltage. Campus D0 uses 12 radials, one UPS interface, no household drops.
* D1 has two 33 kV aluminum feeds per zone, each one radius, three reclosers and two bays per zone. N−1 reroutes one affected zone over its surviving leg. Five minutes of that zone's service is lost in the transfer hour.
* D2 charges 50 MW of rectification and 50 MW distributed inversion, 97.5% efficient each. One 40 kV pole-to-pole circuit per zone spans one radius plus two parallel 11 kV spurs at .05 radius. Two bays per zone. One trunk loss disconnects one zone. Central rectifier failure disables all.
* D3 splits the identical Wave 8 trace equally into five non-pooling nodes. Each has one .18 radius 33 kV feeder and three bays. No fabricated diversity benefit. This tests a spatial split of the output only. Independent plant redesign, validation of integer skid divisibility and separate resource traces remain open.
* D4 routes 0.5/2/5 km from plant fence to UPS with A/B banks, four bays and two interfaces. Each bank contains two 33 kV circuits or one 69 kV circuit. One bank can take full service subject to thermal and voltage gates. No UPS bridging credit.

## Electrical and reliability tests

Balanced, compensated unity sending power factor per series equivalent. For each AC section solve I = P/(√3 m V), line loss = 3 m I²R, and receiving line voltage magnitude = |V − √3 I(R+jX)|. m is parallel circuit count. For DC use I = P/(m V) with twice the single-pole R. Each stage passes its reduced power and voltage fraction forward. Transformer loss is core fraction times rating plus load coefficient times P²/rating, capped at input if de-energized. Per-zone station equivalents use 1.2 times zone MW, .08% core and .6% copper. LV banks use 12.5 MVA per zone, .15% and .9%. Transformer taps and converter control assume no further drop. No unbalanced phase, harmonic, voltage regulator, reactive compensation cost, protection coordination or short-circuit study is implied. The independent scalar calculator uses complex phase voltages and computes loss as the difference of real powers.

Thermal and ±5% voltage gates apply to normal and rerouted paths from 0–100% rated injection and hourly. Violating paths are blocked. Deterministic trunk N−1 outputs include first-hour transfer and steady MW, separate from probability-weighted service. On outages upstream capacity is reserved for each branch. Lost zone output is diverted or curtailed, without redispatch, and common trunk loading uses the original export. D0 uses a shared HV route. Circuits on a common alignment have shared route faults. D4 banks are independent. Correlated storms, restoration queues, other component hazards and simultaneous shared-route A/B loss require field qualification.

[S] [RBTS feeder reliability example](https://onlinelibrary.wiley.com/doi/10.1155/2014/421347) provides .065 feeder failures/km-year and .015 transformer failures/year. [A] Transfer these to the listed MV, LV and grouped pole transformer scenarios. Other line rates and 8–24 h repair assumptions are scenario inputs. Stationary geometric route starts with hourly probability 1−exp(−λ km/8760), geometric repairs. Each DC converter has an independent 2% forced outage fraction and 24 h MTTR. LV line and transformer events use Poisson superposition by group and geometric repairs with 240 h prehistory. Overlapping faults on one LV group only interrupt it once.

Each fresh grid seed 95001–95204 pairs with the corresponding Wave 8 holdout plant draw 94001–94204. Four groups cover nominal / hot weather crossed with 5% / 8% engine FOR, preserving chronological 2020–23, including leap day. Common random streams couple comparable feeder events at each site. 204 independent pairs per group, 816 seed-years per group. E = served energy / contracted energy. H = fraction of hours fully served with 1e−9 MW tolerance. Each group must clear both mean thresholds, a one-sided 95% lower bound for both means (2,000 paired year-block bootstrap resamples over seeds), and 90% of seed-years meeting both. Worst seed-year metrics remain visible. Thresholds 99% developing or 99.9% campus. A valid paired test requires the same plant, geography, contract, anchor target, cost case, group and WACC, and a valid D0 electrical reference. Require at least $10/MWh savings in every group. Lodwar cannot qualify. N−1 MW is reported separately. Price parity with Wave 8's maximum group fence price is asserted to within $0.000001/MWh at full run.

50 MW at the plug is the primary service test. The Wave 8 fence is capped at 50 MW before positive losses. This makes full 50 MW hourly delivery impossible under the fixed export rule. A separate 47.5 MW contract sensitivity measures the effect of reserving 5% at the fence. No net load is retrospectively removed from Wave 8 dispatch or expenses. The smaller contract never counts as the 50 MW mission.

## Productive coupling and provenance

The 312 CSV selections must equal post JSON identities, genomes, flags and all 72 price points. Load every true FIRM row plus one nonqualifying Lodwar comparator. Among T1 FIRM rows at Lodwar maximize min(clean E, clean H, lower95), then fault pass share, then lower base price at 8% and $30 fuel, then cell key. Historical verification is pinned to the review manifest. The Wave 8 build manifest separately pins the shared library. The original weather loader verifies the sealed plant commitment and all 26 holdout files. Only the six released global sites are read. Evaluate the first-seed grid function for exact comparison of every supplied field in each year, including peaks, ramps, spare MW, spill, lost energy and the 24 charging percentiles. These aggregate diagnostics do not contain the chronology required for outage pairing.

In each hour from 09:00 to before 15:00 local solar mean time (UTC midpoint + longitude/15, irradiance positive), take 0%, 25% or 50% of residual renewable spill after plant dispatch, excluding engine dump. Cap by contemporaneous available bus margin after firm service and charging, 25 MW installed, and spur availability. Subtract losses on dedicated 0.5 km 33 kV line and transformer (25 MW aggregate, .1% core, .8% copper). D3 has five equal 5 MW spurs with common outage exposure. All other plants have one. No station or meter purchased at zero uptake. Actual captured and delivered MWh are separately reported. Interruptible delivery contributes to blended price only. Firm E and H cannot benefit from anchor demand. This assumes an available paying productive user and excludes its process equipment.

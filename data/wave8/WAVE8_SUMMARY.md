# Wave 8 | Chronological holdout with fresh fault seeds

CONVERGED

Research only. Production NO-GO, Promotion, G19 and G20 HOLD.

2020–23 weather was observed previously. Fault assumptions, DC adders, bay prices, transfer delays and aging are scenarios. No commercial claim. No inventory quantity supplied for days of fuel on site. Tonnes per day are given instead.

## Whole-wave gate
- MIX T1 zero 2/6 — fewer than four sites with a firm selection
- MIX T2 zero 0/6 — fewer than four sites with a firm selection
- MIX T1 ultra15 2/6 — fewer than four sites with a firm selection
- MIX_TOP T1 ultra15 2/6 — fewer than four sites with a firm selection
- MIX T2 ultra15 2/6 — fewer than four sites with a firm selection
- MIX_TOP T2 ultra15 0/6 — fewer than four sites with a firm selection
## Pair decisions
Base/high wins, misses, unpaired. Site order niamey_niger, jodhpur_india, lodwar_kenya, pecos_texas, gila_bend_arizona, badajoz_spain. Positive paid = extra cost. Limit hits invalidate that site. Underbudget cells force an inconclusive decision.

|Pair|Status|Base|High|Paid $/MWh by site|
|---|---|---|---|---|
|tracker / T1 / zero / ECON / 0.05|KILL|(1, 4, 1)|(1, 4, 1)|-29.61, 10.33, 5.76, 2.09, -0.23, 13.84|
|tracker / T1 / zero / FIRM / 0.05|INCONCLUSIVE|(0, 3, 3)|(0, 3, 3)|-27.83, 10.19, 5.57, 2.50, -0.23, 13.77|
|tracker / T1 / ultra15 / ECON / 0.05|INCONCLUSIVE|(0, 3, 3)|(0, 3, 3)|0.58, 6.93, -6.87, 12.30, 14.55, 5.88|
|tracker / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(0, 2, 4)|(0, 2, 4)|-0.42, 6.56, -6.73, 12.30, 14.22, 5.87|
|tracker / T2 / zero / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-12.69, 16.67, 4.88, 6.32, 8.33, 6.53|
|tracker / T2 / zero / FIRM / 0.05|INCONCLUSIVE|(0, 0, 6)|(0, 0, 6)|-2.37, 15.68, 3.61, 5.36, 11.48, 9.37|
|tracker / T2 / ultra15 / ECON / 0.05|INCONCLUSIVE|(0, 2, 4)|(0, 2, 4)|-1.79, 11.44, -5.57, 7.44, 4.72, 1.24|
|tracker / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(0, 1, 5)|(0, 1, 5)|-1.34, 11.20, -5.04, 7.21, 7.40, 1.52|
|lowwind / T1 / zero / ECON / 0.05|INCONCLUSIVE|(2, 3, 1)|(3, 2, 1)|-1.07, -12.40, -6.27, -29.44, -5.36, -28.49|
|lowwind / T1 / zero / FIRM / 0.05|INCONCLUSIVE|(0, 1, 5)|(0, 1, 5)|-2.49, -12.32, -6.27, -27.88, -5.46, -28.55|
|lowwind / T1 / ultra15 / ECON / 0.05|INCONCLUSIVE|(1, 2, 3)|(1, 2, 3)|-9.66, -11.59, -8.89, -20.00, -2.39, -17.27|
|lowwind / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-9.58, -11.60, -9.17, -20.04, -2.30, -17.42|
|lowwind / T2 / zero / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-31.61, -18.27, 14.96, -23.37, -5.00, -39.97|
|lowwind / T2 / zero / FIRM / 0.05|INCONCLUSIVE|(0, 0, 6)|(0, 0, 6)|0.37, -15.60, 14.96, -21.63, -10.46, -40.06|
|lowwind / T2 / ultra15 / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-17.23, -0.63, 3.35, -17.82, 2.77, -15.84|
|lowwind / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-17.67, -0.63, 2.28, -17.66, 2.72, -16.08|
|P1_total / T1 / zero / ECON / 0.05|INCONCLUSIVE|(2, 3, 1)|(3, 2, 1)|-30.69, -2.06, -0.52, -27.35, -5.59, -14.65|
|P1_total / T1 / zero / FIRM / 0.05|INCONCLUSIVE|(1, 2, 3)|(2, 1, 3)|-30.33, -2.13, -0.70, -25.38, -5.68, -14.78|
|P1_total / T1 / ultra15 / ECON / 0.05|INCONCLUSIVE|(0, 3, 3)|(1, 2, 3)|-9.08, -4.66, -15.76, -7.70, 12.17, -11.39|
|P1_total / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(0, 2, 4)|(1, 1, 4)|-10.00, -5.04, -15.90, -7.74, 11.92, -11.55|
|P1_total / T2 / zero / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-44.29, -1.60, 19.84, -17.05, 3.33, -33.44|
|P1_total / T2 / zero / FIRM / 0.05|INCONCLUSIVE|(0, 0, 6)|(0, 0, 6)|-2.00, 0.08, 18.57, -16.27, 1.02, -30.68|
|P1_total / T2 / ultra15 / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(0, 2, 4)|-19.02, 10.81, -2.22, -10.38, 7.49, -14.60|
|P1_total / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(1, 0, 5)|(0, 1, 5)|-19.02, 10.57, -2.76, -10.45, 10.13, -14.56|
|bus / T1 / zero / FIRM / 0.0|KILL|(2, 4, 0)|(2, 4, 0)|-6.88, -8.45, -6.72, -4.94, 9.21, 4.57|
|bus / T1 / zero / FIRM / 0.02|KILL|(2, 4, 0)|(2, 4, 0)|-6.88, -8.45, -6.72, -4.94, 9.21, 4.57|
|bus / T1 / zero / FIRM / 0.05|KILL|(2, 4, 0)|(2, 4, 0)|-6.88, -8.45, -6.72, -4.94, 9.21, 4.57|
|bus / T1 / zero / FIRM / 0.1|KILL|(2, 4, 0)|(2, 4, 0)|-6.88, -8.45, -6.72, -4.94, 9.21, 4.57|
|bus / T1 / ultra15 / FIRM / 0.0|INCONCLUSIVE|(2, 1, 3)|(2, 1, 3)|-6.54, -8.52, 1.66, 10.08, 15.16, 2.94|
|bus / T1 / ultra15 / FIRM / 0.02|INCONCLUSIVE|(2, 1, 3)|(2, 1, 3)|-6.54, -8.52, 1.66, 10.08, 15.16, 2.94|
|bus / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(3, 2, 1)|(3, 2, 1)|-6.54, -8.52, 1.66, 10.08, 15.16, 2.94|
|bus / T1 / ultra15 / FIRM / 0.1|INCONCLUSIVE|(2, 2, 2)|(2, 2, 2)|-6.54, -8.52, 1.66, 10.08, 15.16, 2.94|
|bus / T2 / zero / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-0.77, 1.28, 16.84, 5.17, -2.50, -0.32|
|bus / T2 / zero / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-0.77, 1.28, 16.84, 5.17, -2.50, -0.32|
|bus / T2 / zero / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-0.77, 1.28, 16.84, 5.17, -2.50, -0.32|
|bus / T2 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-0.77, 1.28, 16.84, 5.17, -2.50, -0.32|
|bus / T2 / ultra15 / FIRM / 0.0|PASS|(6, 0, 0)|(6, 0, 0)|-0.32, 10.48, 1.85, -5.06, 11.66, -1.79|
|bus / T2 / ultra15 / FIRM / 0.02|PASS|(6, 0, 0)|(6, 0, 0)|-0.32, 10.48, 1.85, -5.06, 11.66, -1.79|
|bus / T2 / ultra15 / FIRM / 0.05|PASS|(6, 0, 0)|(6, 0, 0)|-0.32, 10.48, 1.85, -5.06, 11.66, -1.79|
|bus / T2 / ultra15 / FIRM / 0.1|PASS|(5, 1, 0)|(5, 1, 0)|-0.32, 10.48, 1.85, -5.06, 11.66, -1.79|
|bus_1block / T1 / zero / FIRM / 0.0|KILL|(1, 5, 0)|(1, 5, 0)|-1.42, -3.59, -17.98, 2.12, -6.74, -2.76|
|bus_1block / T1 / zero / FIRM / 0.02|KILL|(1, 5, 0)|(1, 5, 0)|-1.42, -3.59, -17.98, 2.12, -6.74, -2.76|
|bus_1block / T1 / zero / FIRM / 0.05|KILL|(1, 5, 0)|(1, 5, 0)|-1.42, -3.59, -17.98, 2.12, -6.74, -2.76|
|bus_1block / T1 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-1.42, -3.59, -17.98, 2.12, -6.74, -2.76|
|bus_1block / T1 / ultra15 / FIRM / 0.0|PASS|(5, 1, 0)|(5, 1, 0)|2.70, 1.28, -7.33, -15.22, 1.19, 5.37|
|bus_1block / T1 / ultra15 / FIRM / 0.02|PASS|(5, 1, 0)|(5, 1, 0)|2.70, 1.28, -7.33, -15.22, 1.19, 5.37|
|bus_1block / T1 / ultra15 / FIRM / 0.05|PASS|(5, 1, 0)|(5, 1, 0)|2.70, 1.28, -7.33, -15.22, 1.19, 5.37|
|bus_1block / T1 / ultra15 / FIRM / 0.1|PASS|(5, 1, 0)|(5, 1, 0)|2.70, 1.28, -7.33, -15.22, 1.19, 5.37|
|bus_1block / T2 / zero / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-4.82, -1.27, 0.80, 1.14, -2.00, 1.81|
|bus_1block / T2 / zero / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-4.82, -1.27, 0.80, 1.14, -2.00, 1.81|
|bus_1block / T2 / zero / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-4.82, -1.27, 0.80, 1.14, -2.00, 1.81|
|bus_1block / T2 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-4.82, -1.27, 0.80, 1.14, -2.00, 1.81|
|bus_1block / T2 / ultra15 / FIRM / 0.0|PASS|(6, 0, 0)|(6, 0, 0)|6.02, -0.66, -7.27, 0.44, -0.52, -2.31|
|bus_1block / T2 / ultra15 / FIRM / 0.02|PASS|(5, 1, 0)|(5, 1, 0)|6.02, -0.66, -7.27, 0.44, -0.52, -2.31|
|bus_1block / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(3, 3, 0)|(3, 3, 0)|6.02, -0.66, -7.27, 0.44, -0.52, -2.31|
|bus_1block / T2 / ultra15 / FIRM / 0.1|KILL|(1, 5, 0)|(1, 5, 0)|6.02, -0.66, -7.27, 0.44, -0.52, -2.31|
|blocks / T1 / zero / FIRM / 0.0|KILL|(1, 4, 1)|(1, 4, 1)|-6.10, -1.27, 2.40, -5.09, 11.13, 4.24|
|blocks / T1 / zero / FIRM / 0.02|KILL|(1, 4, 1)|(1, 4, 1)|-6.10, -1.27, 2.40, -5.09, 11.13, 4.24|
|blocks / T1 / zero / FIRM / 0.05|KILL|(1, 4, 1)|(1, 4, 1)|-6.10, -1.27, 2.40, -5.09, 11.13, 4.24|
|blocks / T1 / zero / FIRM / 0.1|KILL|(2, 4, 0)|(2, 4, 0)|-6.10, -1.27, 2.40, -5.09, 11.13, 4.24|
|blocks / T1 / ultra15 / FIRM / 0.0|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-7.22, 1.77, 3.24, 8.55, 14.37, -2.71|
|blocks / T1 / ultra15 / FIRM / 0.02|INCONCLUSIVE|(1, 1, 4)|(1, 1, 4)|-7.22, 1.77, 3.24, 8.55, 14.37, -2.71|
|blocks / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(1, 2, 3)|(1, 2, 3)|-7.22, 1.77, 3.24, 8.55, 14.37, -2.71|
|blocks / T1 / ultra15 / FIRM / 0.1|INCONCLUSIVE|(1, 2, 3)|(1, 2, 3)|-7.22, 1.77, 3.24, 8.55, 14.37, -2.71|
|blocks / T2 / zero / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-16.64, -20.24, 6.16, -10.07, -12.55, -21.37|
|blocks / T2 / zero / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-16.64, -20.24, 6.16, -10.07, -12.55, -21.37|
|blocks / T2 / zero / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-16.64, -20.24, 6.16, -10.07, -12.55, -21.37|
|blocks / T2 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-16.64, -20.24, 6.16, -10.07, -12.55, -21.37|
|blocks / T2 / ultra15 / FIRM / 0.0|INCONCLUSIVE|(0, 0, 6)|(0, 0, 6)|-6.44, 13.85, 8.27, 5.64, 14.79, 7.50|
|blocks / T2 / ultra15 / FIRM / 0.02|INCONCLUSIVE|(1, 0, 5)|(1, 0, 5)|-6.44, 13.85, 8.27, 5.64, 14.79, 7.50|
|blocks / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(3, 0, 3)|(3, 0, 3)|-6.44, 13.85, 8.27, 5.64, 14.79, 7.50|
|blocks / T2 / ultra15 / FIRM / 0.1|PASS|(4, 1, 1)|(4, 1, 1)|-6.44, 13.85, 8.27, 5.64, 14.79, 7.50|
|blocks_1bus / T1 / zero / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-0.64, 3.59, -8.86, 1.97, -4.82, -3.08|
|blocks_1bus / T1 / zero / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-0.64, 3.59, -8.86, 1.97, -4.82, -3.08|
|blocks_1bus / T1 / zero / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-0.64, 3.59, -8.86, 1.97, -4.82, -3.08|
|blocks_1bus / T1 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-0.64, 3.59, -8.86, 1.97, -4.82, -3.08|
|blocks_1bus / T1 / ultra15 / FIRM / 0.0|INCONCLUSIVE|(3, 3, 0)|(3, 3, 0)|2.02, 11.57, -5.75, -16.75, 0.40, -0.29|
|blocks_1bus / T1 / ultra15 / FIRM / 0.02|INCONCLUSIVE|(3, 3, 0)|(3, 3, 0)|2.02, 11.57, -5.75, -16.75, 0.40, -0.29|
|blocks_1bus / T1 / ultra15 / FIRM / 0.05|KILL|(2, 4, 0)|(2, 4, 0)|2.02, 11.57, -5.75, -16.75, 0.40, -0.29|
|blocks_1bus / T1 / ultra15 / FIRM / 0.1|INCONCLUSIVE|(3, 3, 0)|(3, 3, 0)|2.02, 11.57, -5.75, -16.75, 0.40, -0.29|
|blocks_1bus / T2 / zero / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-20.69, -22.78, -9.88, -14.10, -12.05, -19.24|
|blocks_1bus / T2 / zero / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-20.69, -22.78, -9.88, -14.10, -12.05, -19.24|
|blocks_1bus / T2 / zero / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-20.69, -22.78, -9.88, -14.10, -12.05, -19.24|
|blocks_1bus / T2 / zero / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-20.69, -22.78, -9.88, -14.10, -12.05, -19.24|
|blocks_1bus / T2 / ultra15 / FIRM / 0.0|KILL|(0, 6, 0)|(0, 6, 0)|-0.10, 2.71, -0.84, 11.15, 2.61, 6.98|
|blocks_1bus / T2 / ultra15 / FIRM / 0.02|KILL|(0, 6, 0)|(0, 6, 0)|-0.10, 2.71, -0.84, 11.15, 2.61, 6.98|
|blocks_1bus / T2 / ultra15 / FIRM / 0.05|KILL|(0, 6, 0)|(0, 6, 0)|-0.10, 2.71, -0.84, 11.15, 2.61, 6.98|
|blocks_1bus / T2 / ultra15 / FIRM / 0.1|KILL|(0, 6, 0)|(0, 6, 0)|-0.10, 2.71, -0.84, 11.15, 2.61, 6.98|
|topup / T1 / ultra15 / ECON / 0.05|INCONCLUSIVE|(2, 0, 4)|(2, 0, 4)|4.49, 15.49, 1.44, -10.18, -15.51, -0.94|
|topup / T1 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(2, 0, 4)|(2, 0, 4)|4.63, 15.08, 1.67, -10.16, -15.52, -0.89|
|topup / T2 / ultra15 / ECON / 0.05|INCONCLUSIVE|(1, 1, 4)|(0, 2, 4)|8.44, -8.09, 3.76, 16.85, -7.52, 11.96|
|topup / T2 / ultra15 / FIRM / 0.05|INCONCLUSIVE|(0, 2, 4)|(0, 2, 4)|8.10, -10.10, 4.14, 2.00, -7.58, 11.91|
## Plants
Lost hours report four groups, normal/heated by 5/8% FOR. Columns below take the worst group for bus, blocks, engines and all faults separately.

|Cell|Trial|Firm|Bounds|Base 8 / 15%|Lost hours by cause|
|---|---|---|---|---|---|
|niamey_niger / SAT / zero / T1 / ECON|158606|False|[]|129.43 / 210.82||
|niamey_niger / SAT / zero / T1 / FIRM|231362|False|[]|131.54 / 214.37|43.8 / 70.7 / 39.0 / 75.6|
|niamey_niger / SAT / zero / T2 / ECON|460251|False|[]|185.62 / 304.30||
|niamey_niger / SAT / zero / T2 / FIRM|460623|False|[]|150.97 / 247.85|6.4 / 3.5 / 1.8 / 8.1|
|niamey_niger / SAT / ultra15 / T1 / ECON|849628|False|[]|125.51 / 203.85||
|niamey_niger / SAT / ultra15 / T1 / FIRM|825438|False|[]|126.22 / 204.64|8.8 / 21.9 / 30.8 / 64.9|
|niamey_niger / SAT / ultra15 / T2 / ECON|862083|False|[]|141.80 / 232.73||
|niamey_niger / SAT / ultra15 / T2 / FIRM|838477|True|[]|143.05 / 234.60|4.7 / 0.3 / 0.0 / 5.0|
|niamey_niger / MIX / zero / T1 / ECON|854622|False|[]|128.36 / 211.69||
|niamey_niger / MIX / zero / T1 / FIRM|423744|False|[]|129.04 / 212.73|41.3 / 80.1 / 36.0 / 85.6|
|niamey_niger / MIX / zero / T2 / ECON|448147|False|[]|154.01 / 253.41||
|niamey_niger / MIX / zero / T2 / FIRM|563335|False|[]|151.34 / 249.41|6.4 / 2.0 / 1.8 / 6.7|
|niamey_niger / MIX / ultra15 / T1 / ECON|193556|False|[]|115.85 / 186.98||
|niamey_niger / MIX / ultra15 / T1 / FIRM|185298|False|[]|116.64 / 187.82|6.4 / 13.1 / 31.0 / 58.5|
|niamey_niger / MIX / ultra15 / T2 / ECON|733835|False|[]|124.57 / 202.53||
|niamey_niger / MIX / ultra15 / T2 / FIRM|768407|False|[]|125.38 / 203.35|4.7 / 0.2 / 0.2 / 5.5|
|niamey_niger / MIX_1B / zero / T1 / ECON|799900|False|[]|125.32 / 205.85||
|niamey_niger / MIX_1B / zero / T1 / FIRM|855954|False|[]|136.57 / 223.77|26.6 / 45.9 / 0.0 / 72.4|
|niamey_niger / MIX_1B / zero / T2 / ECON|813125|False|[]|141.73 / 231.54||
|niamey_niger / MIX_1B / zero / T2 / FIRM|587927|False|[]|172.79 / 281.20|26.6 / 5.1 / 0.0 / 31.7|
|niamey_niger / MIX_1B / ultra15 / T1 / ECON|313368|False|[]|118.57 / 192.47||
|niamey_niger / MIX_1B / ultra15 / T1 / FIRM|301632|False|[]|121.16 / 195.27|26.6 / 0.0 / 10.7 / 74.5|
|niamey_niger / MIX_1B / ultra15 / T2 / ECON|845575|False|[]|123.38 / 200.65||
|niamey_niger / MIX_1B / ultra15 / T2 / FIRM|792601|False|[]|125.79 / 203.30|26.6 / 0.0 / 0.2 / 27.8|
|niamey_niger / MIX_AB / zero / T1 / ECON|498844|False|[]|125.91 / 207.92||
|niamey_niger / MIX_AB / zero / T1 / FIRM|818306|False|[]|135.15 / 221.49|6.5 / 59.8 / 1.8 / 65.2|
|niamey_niger / MIX_AB / zero / T2 / ECON|677973|False|[]|148.96 / 243.57||
|niamey_niger / MIX_AB / zero / T2 / FIRM|403599|False|[]|167.98 / 273.28|4.7 / 6.6 / 0.0 / 11.3|
|niamey_niger / MIX_AB / ultra15 / T1 / ECON|849030|False|[]|122.77 / 199.78||
|niamey_niger / MIX_AB / ultra15 / T1 / FIRM|743428|False|[]|123.85 / 200.88|4.7 / 4.9 / 4.1 / 15.7|
|niamey_niger / MIX_AB / ultra15 / T2 / ECON|765707|False|[]|124.85 / 202.95||
|niamey_niger / MIX_AB / ultra15 / T2 / FIRM|825053|False|[]|131.82 / 212.95|4.7 / 0.0 / 0.0 / 5.5|
|niamey_niger / MIX_4B / zero / T1 / ECON|773568|False|[]|134.55 / 223.10||
|niamey_niger / MIX_4B / zero / T1 / FIRM|643802|False|[]|135.93 / 225.34|47.8 / 52.4 / 20.8 / 79.4|
|niamey_niger / MIX_4B / zero / T2 / ECON|415313|False|[]|144.70 / 238.10||
|niamey_niger / MIX_4B / zero / T2 / FIRM|520915|False|[]|152.11 / 250.25|26.6 / 0.6 / 0.0 / 27.2|
|niamey_niger / MIX_4B / ultra15 / T1 / ECON|835226|False|[]|122.35 / 199.46||
|niamey_niger / MIX_4B / ultra15 / T1 / FIRM|827738|True|[]|123.18 / 200.52|26.6 / 0.6 / 9.5 / 37.3|
|niamey_niger / MIX_4B / ultra15 / T2 / ECON|716959|False|[]|124.41 / 202.26||
|niamey_niger / MIX_4B / ultra15 / T2 / FIRM|785307|False|[]|125.70 / 203.79|26.6 / 0.0 / 0.7 / 27.6|
|niamey_niger / MIX_TOP / ultra15 / T1 / ECON|547392|False|[]|120.34 / 196.12||
|niamey_niger / MIX_TOP / ultra15 / T1 / FIRM|575830|False|[]|121.26 / 197.08|4.7 / 5.6 / 29.1 / 58.9|
|niamey_niger / MIX_TOP / ultra15 / T2 / ECON|782229|False|[]|133.00 / 218.60||
|niamey_niger / MIX_TOP / ultra15 / T2 / FIRM|752463|False|[]|133.48 / 219.09|4.7 / 0.3 / 0.2 / 5.2|
|niamey_niger / FIX / zero / T1 / ECON|844232|False|[]|159.05 / 264.55||
|niamey_niger / FIX / zero / T1 / FIRM|844232|True|[]|159.37 / 265.09|17.0 / 34.0 / 10.5 / 41.1|
|niamey_niger / FIX / zero / T2 / ECON|365957|False|[]|198.30 / 322.94||
|niamey_niger / FIX / zero / T2 / FIRM|782603|False|[]|153.34 / 252.74|6.4 / 2.5 / 1.8 / 7.2|
|niamey_niger / FIX / ultra15 / T1 / ECON|371906|False|[]|124.93 / 204.03||
|niamey_niger / FIX / ultra15 / T1 / FIRM|357700|False|[]|126.64 / 205.78|4.7 / 0.2 / 25.5 / 66.3|
|niamey_niger / FIX / ultra15 / T2 / ECON|866885|False|[]|143.59 / 235.95||
|niamey_niger / FIX / ultra15 / T2 / FIRM|803741|False|[]|144.39 / 236.77|4.7 / 0.0 / 0.1 / 4.9|
|jodhpur_india / SAT / zero / T1 / ECON|110258|False|[]|159.32 / 262.38||
|jodhpur_india / SAT / zero / T1 / FIRM|110258|False|[]|159.64 / 262.90|61.8 / 88.6 / 56.0 / 94.5|
|jodhpur_india / SAT / zero / T2 / ECON|866361|False|[]|177.86 / 293.11||
|jodhpur_india / SAT / zero / T2 / FIRM|861555|False|[]|183.32 / 302.16|11.9 / 11.9 / 7.2 / 16.5|
|jodhpur_india / SAT / ultra15 / T1 / ECON|841960|False|[]|144.59 / 235.36||
|jodhpur_india / SAT / ultra15 / T1 / FIRM|841960|False|[]|145.28 / 236.10|4.7 / 7.1 / 32.2 / 58.7|
|jodhpur_india / SAT / ultra15 / T2 / ECON|308029|False|[]|158.25 / 258.18||
|jodhpur_india / SAT / ultra15 / T2 / FIRM|279591|False|[]|158.86 / 258.81|4.7 / 0.4 / 0.0 / 5.1|
|jodhpur_india / MIX / zero / T1 / ECON|438380|False|[]|146.93 / 243.05||
|jodhpur_india / MIX / zero / T1 / FIRM|438380|False|[]|147.32 / 243.69|61.8 / 109.6 / 56.0 / 115.5|
|jodhpur_india / MIX / zero / T2 / ECON|367909|False|[]|159.58 / 263.22||
|jodhpur_india / MIX / zero / T2 / FIRM|374839|False|[]|167.72 / 276.40|10.2 / 9.1 / 5.5 / 13.8|
|jodhpur_india / MIX / ultra15 / T1 / ECON|750568|False|[]|133.00 / 217.07||
|jodhpur_india / MIX / ultra15 / T1 / FIRM|632672|False|[]|133.68 / 217.83|10.6 / 27.2 / 34.1 / 70.6|
|jodhpur_india / MIX / ultra15 / T2 / ECON|244279|False|[]|157.61 / 257.38||
|jodhpur_india / MIX / ultra15 / T2 / FIRM|289579|True|[]|158.23 / 258.02|4.7 / 0.5 / 0.0 / 5.1|
|jodhpur_india / MIX_1B / zero / T1 / ECON|642472|False|[]|144.59 / 238.41||
|jodhpur_india / MIX_1B / zero / T1 / FIRM|369266|False|[]|152.18 / 250.02|56.4 / 83.6 / 30.0 / 109.9|
|jodhpur_india / MIX_1B / zero / T2 / ECON|765361|False|[]|155.63 / 256.23||
|jodhpur_india / MIX_1B / zero / T2 / FIRM|548979|False|[]|189.22 / 308.42|26.6 / 9.5 / 0.0 / 36.0|
|jodhpur_india / MIX_1B / ultra15 / T1 / ECON|692394|False|[]|128.75 / 209.64||
|jodhpur_india / MIX_1B / ultra15 / T1 / FIRM|651104|False|[]|130.63 / 212.41|26.6 / 11.3 / 11.3 / 70.5|
|jodhpur_india / MIX_1B / ultra15 / T2 / ECON|252727|False|[]|143.12 / 233.42||
|jodhpur_india / MIX_1B / ultra15 / T2 / FIRM|270199|False|[]|145.04 / 235.61|26.6 / 0.0 / 0.1 / 26.7|
|jodhpur_india / MIX_AB / zero / T1 / ECON|772640|False|[]|147.72 / 242.92||
|jodhpur_india / MIX_AB / zero / T1 / FIRM|730022|False|[]|148.59 / 244.36|51.4 / 112.3 / 46.0 / 117.9|
|jodhpur_india / MIX_AB / zero / T2 / ECON|762869|False|[]|159.32 / 261.03||
|jodhpur_india / MIX_AB / zero / T2 / FIRM|696247|False|[]|187.96 / 306.31|4.7 / 10.3 / 0.0 / 15.0|
|jodhpur_india / MIX_AB / ultra15 / T1 / ECON|521342|False|[]|130.65 / 212.99||
|jodhpur_india / MIX_AB / ultra15 / T1 / FIRM|427636|False|[]|131.91 / 214.26|4.7 / 5.6 / 12.6 / 36.7|
|jodhpur_india / MIX_AB / ultra15 / T2 / ECON|707747|False|[]|143.51 / 234.26||
|jodhpur_india / MIX_AB / ultra15 / T2 / FIRM|790885|False|[]|144.38 / 235.15|4.7 / 0.0 / 0.1 / 5.7|
|jodhpur_india / MIX_4B / zero / T1 / ECON|863482|False|[]|155.01 / 257.17||
|jodhpur_india / MIX_4B / zero / T1 / FIRM|863482|False|[]|155.77 / 258.43|79.0 / 75.7 / 52.5 / 102.2|
|jodhpur_india / MIX_4B / zero / T2 / ECON|273657|False|[]|158.25 / 261.23||
|jodhpur_india / MIX_4B / zero / T2 / FIRM|539003|False|[]|166.44 / 274.06|31.6 / 8.3 / 5.0 / 34.9|
|jodhpur_india / MIX_4B / ultra15 / T1 / ECON|775540|False|[]|141.25 / 230.22||
|jodhpur_india / MIX_4B / ultra15 / T1 / FIRM|766326|False|[]|142.20 / 231.46|27.3 / 11.2 / 12.2 / 54.3|
|jodhpur_india / MIX_4B / ultra15 / T2 / ECON|455867|False|[]|146.73 / 240.76||
|jodhpur_india / MIX_4B / ultra15 / T2 / FIRM|428385|False|[]|147.76 / 242.07|26.6 / 0.0 / 0.0 / 26.6|
|jodhpur_india / MIX_TOP / ultra15 / T1 / ECON|71856|False|[]|148.49 / 242.47||
|jodhpur_india / MIX_TOP / ultra15 / T1 / FIRM|68776|False|[]|148.76 / 242.87|47.3 / 60.4 / 44.1 / 68.5|
|jodhpur_india / MIX_TOP / ultra15 / T2 / ECON|764391|False|[]|149.52 / 244.15||
|jodhpur_india / MIX_TOP / ultra15 / T2 / FIRM|603691|False|[]|148.13 / 241.41|4.7 / 0.1 / 0.1 / 5.1|
|jodhpur_india / FIX / zero / T1 / ECON|208368|False|[]|148.99 / 246.50||
|jodhpur_india / FIX / zero / T1 / FIRM|158050|False|[]|149.45 / 247.26|59.9 / 100.3 / 54.5 / 105.9|
|jodhpur_india / FIX / zero / T2 / ECON|849443|False|[]|161.19 / 266.34||
|jodhpur_india / FIX / zero / T2 / FIRM|795115|False|[]|167.64 / 276.66|12.2 / 13.7 / 7.5 / 18.5|
|jodhpur_india / FIX / ultra15 / T1 / ECON|122364|False|[]|137.65 / 224.88||
|jodhpur_india / FIX / ultra15 / T1 / FIRM|119868|False|[]|138.71 / 225.97|4.7 / 0.1 / 31.2 / 57.0|
|jodhpur_india / FIX / ultra15 / T2 / ECON|652287|False|[]|146.81 / 239.72||
|jodhpur_india / FIX / ultra15 / T2 / FIRM|616547|False|[]|147.66 / 240.60|4.7 / 0.1 / 0.2 / 6.1|
|lodwar_kenya / SAT / zero / T1 / ECON|851788|False|[]|146.13 / 241.52||
|lodwar_kenya / SAT / zero / T1 / FIRM|851788|False|[]|146.41 / 241.99|50.8 / 67.1 / 45.0 / 73.3|
|lodwar_kenya / SAT / zero / T2 / ECON|846983|False|[]|167.17 / 274.89||
|lodwar_kenya / SAT / zero / T2 / FIRM|846983|False|[]|167.22 / 274.97|6.2 / 2.9 / 1.5 / 7.6|
|lodwar_kenya / SAT / ultra15 / T1 / ECON|678212|False|[]|129.88 / 212.37||
|lodwar_kenya / SAT / ultra15 / T1 / FIRM|678212|False|[]|130.93 / 213.46|5.7 / 27.7 / 22.8 / 52.8|
|lodwar_kenya / SAT / ultra15 / T2 / ECON|154079|False|[]|133.48 / 216.96||
|lodwar_kenya / SAT / ultra15 / T2 / FIRM|136793|False|[]|134.92 / 218.41|4.7 / 0.0 / 0.4 / 5.5|
|lodwar_kenya / MIX / zero / T1 / ECON|806466|False|[]|139.85 / 229.75||
|lodwar_kenya / MIX / zero / T1 / FIRM|806466|False|[]|140.14 / 230.23|50.9 / 79.8 / 45.2 / 85.6|
|lodwar_kenya / MIX / zero / T2 / ECON|512151|False|[]|182.13 / 301.63||
|lodwar_kenya / MIX / zero / T2 / FIRM|512151|False|[]|182.17 / 301.70|5.7 / 2.0 / 1.0 / 6.8|
|lodwar_kenya / MIX / ultra15 / T1 / ECON|736394|False|[]|120.99 / 196.70||
|lodwar_kenya / MIX / ultra15 / T1 / FIRM|719320|False|[]|121.76 / 197.50|4.7 / 0.4 / 20.2 / 34.0|
|lodwar_kenya / MIX / ultra15 / T2 / ECON|746379|False|[]|136.83 / 225.33||
|lodwar_kenya / MIX / ultra15 / T2 / FIRM|818205|False|[]|137.20 / 225.72|4.7 / 0.2 / 0.2 / 5.3|
|lodwar_kenya / MIX_1B / zero / T1 / ECON|394842|False|[]|153.86 / 252.61||
|lodwar_kenya / MIX_1B / zero / T1 / FIRM|523466|False|[]|155.73 / 255.68|91.5 / 114.9 / 65.2 / 141.1|
|lodwar_kenya / MIX_1B / zero / T2 / ECON|614093|False|[]|158.72 / 259.71||
|lodwar_kenya / MIX_1B / zero / T2 / FIRM|577795|False|[]|175.22 / 285.27|27.4 / 9.8 / 0.8 / 36.4|
|lodwar_kenya / MIX_1B / ultra15 / T1 / ECON|150422|False|[]|124.62 / 204.21||
|lodwar_kenya / MIX_1B / ultra15 / T1 / FIRM|160220|False|[]|125.85 / 205.71|26.6 / 8.6 / 7.7 / 53.8|
|lodwar_kenya / MIX_1B / ultra15 / T2 / ECON|436879|False|[]|134.94 / 221.40||
|lodwar_kenya / MIX_1B / ultra15 / T2 / FIRM|378117|False|[]|136.20 / 222.92|26.6 / 0.0 / 0.2 / 28.1|
|lodwar_kenya / MIX_AB / zero / T1 / ECON|438022|False|[]|137.12 / 224.72||
|lodwar_kenya / MIX_AB / zero / T1 / FIRM|438022|False|[]|137.75 / 225.75|49.6 / 100.7 / 44.5 / 105.9|
|lodwar_kenya / MIX_AB / zero / T2 / ECON|547661|False|[]|167.70 / 273.88||
|lodwar_kenya / MIX_AB / zero / T2 / FIRM|488155|False|[]|176.01 / 286.54|6.2 / 10.9 / 1.5 / 15.7|
|lodwar_kenya / MIX_AB / ultra15 / T1 / ECON|364870|False|[]|116.69 / 189.27||
|lodwar_kenya / MIX_AB / ultra15 / T1 / FIRM|292884|False|[]|118.52 / 191.13|4.7 / 0.0 / 19.6 / 47.2|
|lodwar_kenya / MIX_AB / ultra15 / T2 / ECON|344903|False|[]|127.74 / 207.91||
|lodwar_kenya / MIX_AB / ultra15 / T2 / FIRM|374483|False|[]|128.93 / 209.12|4.7 / 0.0 / 0.4 / 5.8|
|lodwar_kenya / MIX_4B / zero / T1 / ECON|343390|False|[]|146.13 / 242.16||
|lodwar_kenya / MIX_4B / zero / T1 / FIRM|343390|False|[]|146.86 / 243.37|73.3 / 67.9 / 46.5 / 94.7|
|lodwar_kenya / MIX_4B / zero / T2 / ECON|588743|False|[]|161.60 / 265.06||
|lodwar_kenya / MIX_4B / zero / T2 / FIRM|430539|False|[]|165.34 / 271.38|27.6 / 2.4 / 1.0 / 29.0|
|lodwar_kenya / MIX_4B / ultra15 / T1 / ECON|152342|False|[]|119.05 / 193.38||
|lodwar_kenya / MIX_4B / ultra15 / T1 / FIRM|123532|False|[]|120.11 / 194.68|26.6 / 0.4 / 20.2 / 55.6|
|lodwar_kenya / MIX_4B / ultra15 / T2 / ECON|868483|False|[]|134.50 / 221.15||
|lodwar_kenya / MIX_4B / ultra15 / T2 / FIRM|864845|False|[]|135.36 / 222.26|26.6 / 0.0 / 0.1 / 26.9|
|lodwar_kenya / MIX_TOP / ultra15 / T1 / ECON|621008|False|[]|122.43 / 198.39||
|lodwar_kenya / MIX_TOP / ultra15 / T1 / FIRM|608528|False|[]|123.44 / 199.43|4.7 / 0.6 / 35.6 / 53.6|
|lodwar_kenya / MIX_TOP / ultra15 / T2 / ECON|858315|False|[]|140.58 / 231.95||
|lodwar_kenya / MIX_TOP / ultra15 / T2 / FIRM|813599|False|[]|141.34 / 232.72|4.7 / 0.0 / 0.2 / 5.4|
|lodwar_kenya / FIX / zero / T1 / ECON|181316|False|[]|140.37 / 232.94||
|lodwar_kenya / FIX / zero / T1 / FIRM|221066|False|[]|140.84 / 233.73|51.4 / 78.2 / 45.5 / 84.6|
|lodwar_kenya / FIX / zero / T2 / ECON|857733|False|[]|162.28 / 267.33||
|lodwar_kenya / FIX / zero / T2 / FIRM|474331|False|[]|163.61 / 270.09|5.9 / 1.9 / 1.2 / 6.7|
|lodwar_kenya / FIX / ultra15 / T1 / ECON|640980|False|[]|136.75 / 224.76||
|lodwar_kenya / FIX / ultra15 / T1 / FIRM|547858|False|[]|137.66 / 225.69|4.7 / 1.1 / 15.4 / 30.6|
|lodwar_kenya / FIX / ultra15 / T2 / ECON|221839|False|[]|139.05 / 227.11||
|lodwar_kenya / FIX / ultra15 / T2 / FIRM|192471|False|[]|139.96 / 228.04|4.7 / 0.2 / 0.2 / 5.0|
|pecos_texas / SAT / zero / T1 / ECON|512364|False|[]|161.52 / 265.99||
|pecos_texas / SAT / zero / T1 / FIRM|563638|False|[]|162.01 / 266.03|21.0 / 43.5 / 16.2 / 48.3|
|pecos_texas / SAT / zero / T2 / ECON|273121|False|[]|181.38 / 298.10||
|pecos_texas / SAT / zero / T2 / FIRM|544043|False|[]|185.00 / 303.66|11.2 / 8.5 / 6.5 / 13.2|
|pecos_texas / SAT / ultra15 / T1 / ECON|665020|False|[]|149.14 / 244.53||
|pecos_texas / SAT / ultra15 / T1 / FIRM|659444|True|[]|149.53 / 244.93|4.7 / 0.2 / 12.5 / 21.0|
|pecos_texas / SAT / ultra15 / T2 / ECON|830315|False|[]|153.22 / 250.95||
|pecos_texas / SAT / ultra15 / T2 / FIRM|638707|True|[]|153.53 / 251.28|4.7 / 0.3 / 0.0 / 4.8|
|pecos_texas / MIX / zero / T1 / ECON|218212|False|[]|132.08 / 216.85||
|pecos_texas / MIX / zero / T1 / FIRM|198642|True|[]|134.13 / 220.14|15.3 / 43.6 / 10.5 / 48.4|
|pecos_texas / MIX / zero / T2 / ECON|398509|False|[]|158.01 / 260.61||
|pecos_texas / MIX / zero / T2 / FIRM|463219|False|[]|163.37 / 269.36|7.7 / 4.8 / 3.0 / 9.5|
|pecos_texas / MIX / ultra15 / T1 / ECON|832442|False|[]|129.14 / 212.77||
|pecos_texas / MIX / ultra15 / T1 / FIRM|832442|True|[]|129.49 / 213.14|4.7 / 8.9 / 7.1 / 18.7|
|pecos_texas / MIX / ultra15 / T2 / ECON|215347|False|[]|135.39 / 220.89||
|pecos_texas / MIX / ultra15 / T2 / FIRM|214391|True|[]|135.87 / 221.37|4.7 / 0.0 / 0.0 / 4.7|
|pecos_texas / MIX_1B / zero / T1 / ECON|292724|False|[]|130.13 / 214.02||
|pecos_texas / MIX_1B / zero / T1 / FIRM|375650|False|[]|137.10 / 224.60|37.5 / 33.6 / 11.0 / 60.0|
|pecos_texas / MIX_1B / zero / T2 / ECON|380669|False|[]|155.35 / 256.23||
|pecos_texas / MIX_1B / zero / T2 / FIRM|717815|False|[]|172.31 / 280.17|29.1 / 6.7 / 2.5 / 33.2|
|pecos_texas / MIX_1B / ultra15 / T1 / ECON|870072|False|[]|134.71 / 218.97||
|pecos_texas / MIX_1B / ultra15 / T1 / FIRM|845484|False|[]|136.15 / 220.68|26.6 / 0.0 / 10.9 / 48.5|
|pecos_texas / MIX_1B / ultra15 / T2 / ECON|855867|False|[]|128.41 / 207.84||
|pecos_texas / MIX_1B / ultra15 / T2 / FIRM|842405|False|[]|129.78 / 209.45|26.6 / 0.0 / 0.0 / 26.6|
|pecos_texas / MIX_AB / zero / T1 / ECON|689380|False|[]|130.12 / 213.76||
|pecos_texas / MIX_AB / zero / T1 / FIRM|264874|False|[]|139.22 / 229.06|10.7 / 48.4 / 6.0 / 53.0|
|pecos_texas / MIX_AB / zero / T2 / ECON|369893|False|[]|152.50 / 250.14||
|pecos_texas / MIX_AB / zero / T2 / FIRM|788663|False|[]|173.44 / 281.64|6.7 / 5.2 / 2.0 / 9.9|
|pecos_texas / MIX_AB / ultra15 / T1 / ECON|863730|False|[]|119.67 / 195.37||
|pecos_texas / MIX_AB / ultra15 / T1 / FIRM|819944|False|[]|120.93 / 196.66|4.7 / 0.0 / 10.6 / 27.4|
|pecos_texas / MIX_AB / ultra15 / T2 / ECON|324011|False|[]|129.19 / 210.04||
|pecos_texas / MIX_AB / ultra15 / T2 / FIRM|280995|False|[]|130.22 / 211.08|4.7 / 0.0 / 0.0 / 4.7|
|pecos_texas / MIX_4B / zero / T1 / ECON|840312|False|[]|138.60 / 227.26||
|pecos_texas / MIX_4B / zero / T1 / FIRM|840312|False|[]|139.07 / 228.04|41.2 / 29.4 / 14.8 / 55.9|
|pecos_texas / MIX_4B / zero / T2 / ECON|690553|False|[]|154.78 / 254.43||
|pecos_texas / MIX_4B / zero / T2 / FIRM|360311|False|[]|158.21 / 259.78|27.8 / 2.8 / 1.2 / 29.4|
|pecos_texas / MIX_4B / ultra15 / T1 / ECON|673082|False|[]|118.76 / 192.94||
|pecos_texas / MIX_4B / ultra15 / T1 / FIRM|673082|False|[]|119.41 / 193.82|26.6 / 16.3 / 9.3 / 46.5|
|pecos_texas / MIX_4B / ultra15 / T2 / ECON|593211|False|[]|140.03 / 230.40||
|pecos_texas / MIX_4B / ultra15 / T2 / FIRM|591273|False|[]|140.93 / 231.57|26.6 / 0.0 / 0.1 / 26.7|
|pecos_texas / MIX_TOP / ultra15 / T1 / ECON|663286|False|[]|118.96 / 194.10||
|pecos_texas / MIX_TOP / ultra15 / T1 / FIRM|708214|True|[]|119.33 / 194.49|5.2 / 12.9 / 13.3 / 29.5|
|pecos_texas / MIX_TOP / ultra15 / T2 / ECON|792681|False|[]|152.25 / 246.93||
|pecos_texas / MIX_TOP / ultra15 / T2 / FIRM|711083|False|[]|137.86 / 224.28|4.7 / 0.4 / 0.1 / 5.2|
|pecos_texas / FIX / zero / T1 / ECON|724148|False|[]|159.43 / 262.13||
|pecos_texas / FIX / zero / T1 / FIRM|724148|True|[]|159.52 / 262.27|17.2 / 37.8 / 12.5 / 42.6|
|pecos_texas / FIX / zero / T2 / ECON|872555|False|[]|175.05 / 287.31||
|pecos_texas / FIX / zero / T2 / FIRM|310955|False|[]|179.65 / 294.66|7.4 / 4.8 / 2.8 / 9.5|
|pecos_texas / FIX / ultra15 / T1 / ECON|465894|False|[]|136.84 / 223.10||
|pecos_texas / FIX / ultra15 / T1 / FIRM|468390|True|[]|137.23 / 223.51|5.2 / 1.9 / 12.5 / 22.3|
|pecos_texas / FIX / ultra15 / T2 / ECON|465523|False|[]|145.78 / 239.70||
|pecos_texas / FIX / ultra15 / T2 / FIRM|483951|True|[]|146.32 / 240.26|4.7 / 0.0 / 0.2 / 5.0|
|gila_bend_arizona / SAT / zero / T1 / ECON|791364|False|[]|172.92 / 284.51||
|gila_bend_arizona / SAT / zero / T1 / FIRM|791364|True|[]|173.12 / 284.83|20.4 / 42.6 / 15.5 / 47.7|
|gila_bend_arizona / SAT / zero / T2 / ECON|308097|False|[]|187.24 / 308.43||
|gila_bend_arizona / SAT / zero / T2 / FIRM|296599|False|[]|196.55 / 323.57|8.4 / 4.8 / 3.8 / 9.4|
|gila_bend_arizona / SAT / ultra15 / T1 / ECON|764680|False|[]|149.57 / 245.00||
|gila_bend_arizona / SAT / ultra15 / T1 / FIRM|764680|True|[]|150.00 / 245.45|4.7 / 5.4 / 15.8 / 28.9|
|gila_bend_arizona / SAT / ultra15 / T2 / ECON|535235|False|[]|149.97 / 245.19||
|gila_bend_arizona / SAT / ultra15 / T2 / FIRM|593413|False|[]|150.66 / 245.89|4.7 / 0.0 / 0.4 / 5.7|
|gila_bend_arizona / MIX / zero / T1 / ECON|674268|False|[]|167.56 / 277.65||
|gila_bend_arizona / MIX / zero / T1 / FIRM|674268|True|[]|167.66 / 277.82|11.9 / 13.3 / 7.0 / 18.2|
|gila_bend_arizona / MIX / zero / T2 / ECON|768905|False|[]|182.24 / 299.77||
|gila_bend_arizona / MIX / zero / T2 / FIRM|645087|False|[]|186.08 / 305.75|8.4 / 4.9 / 3.8 / 9.5|
|gila_bend_arizona / MIX / ultra15 / T1 / ECON|542938|False|[]|147.18 / 243.54||
|gila_bend_arizona / MIX / ultra15 / T1 / FIRM|152606|True|[]|147.70 / 244.07|4.7 / 1.0 / 16.4 / 27.8|
|gila_bend_arizona / MIX / ultra15 / T2 / ECON|840733|False|[]|152.74 / 251.58||
|gila_bend_arizona / MIX / ultra15 / T2 / FIRM|791185|False|[]|153.38 / 252.24|4.7 / 0.0 / 0.3 / 5.2|
|gila_bend_arizona / MIX_1B / zero / T1 / ECON|571140|False|[]|148.94 / 245.22||
|gila_bend_arizona / MIX_1B / zero / T1 / FIRM|640656|False|[]|163.27 / 268.17|30.3 / 37.0 / 3.8 / 63.6|
|gila_bend_arizona / MIX_1B / zero / T2 / ECON|726849|False|[]|174.38 / 285.84||
|gila_bend_arizona / MIX_1B / zero / T2 / FIRM|762563|False|[]|200.63 / 326.74|30.3 / 8.3 / 3.8 / 34.9|
|gila_bend_arizona / MIX_1B / ultra15 / T1 / ECON|487260|False|[]|129.94 / 211.65||
|gila_bend_arizona / MIX_1B / ultra15 / T1 / FIRM|445200|False|[]|132.14 / 214.12|26.6 / 0.0 / 9.9 / 60.3|
|gila_bend_arizona / MIX_1B / ultra15 / T2 / ECON|342467|False|[]|136.87 / 223.25||
|gila_bend_arizona / MIX_1B / ultra15 / T2 / FIRM|297751|False|[]|139.11 / 225.75|26.6 / 0.0 / 0.2 / 27.7|
|gila_bend_arizona / MIX_AB / zero / T1 / ECON|392016|False|[]|148.44 / 244.81||
|gila_bend_arizona / MIX_AB / zero / T1 / FIRM|443662|True|[]|156.53 / 256.52|8.5 / 38.1 / 3.8 / 42.9|
|gila_bend_arizona / MIX_AB / zero / T2 / ECON|711133|False|[]|171.48 / 281.69||
|gila_bend_arizona / MIX_AB / zero / T2 / FIRM|256091|False|[]|198.63 / 324.18|8.4 / 9.0 / 3.8 / 13.7|
|gila_bend_arizona / MIX_AB / ultra15 / T1 / ECON|729934|False|[]|131.90 / 216.47||
|gila_bend_arizona / MIX_AB / ultra15 / T1 / FIRM|555028|False|[]|133.33 / 217.93|4.7 / 7.4 / 17.6 / 46.4|
|gila_bend_arizona / MIX_AB / ultra15 / T2 / ECON|762967|False|[]|136.80 / 222.98||
|gila_bend_arizona / MIX_AB / ultra15 / T2 / FIRM|779085|False|[]|138.59 / 224.78|4.7 / 0.0 / 0.2 / 5.7|
|gila_bend_arizona / MIX_4B / zero / T1 / ECON|421016|False|[]|157.85 / 260.88||
|gila_bend_arizona / MIX_4B / zero / T1 / FIRM|421016|False|[]|158.45 / 261.87|49.1 / 32.7 / 22.5 / 59.4|
|gila_bend_arizona / MIX_4B / zero / T2 / ECON|802905|False|[]|179.91 / 294.32||
|gila_bend_arizona / MIX_4B / zero / T2 / FIRM|782751|False|[]|188.59 / 308.35|30.3 / 4.1 / 3.8 / 30.7|
|gila_bend_arizona / MIX_4B / ultra15 / T1 / ECON|612626|False|[]|131.64 / 214.82||
|gila_bend_arizona / MIX_4B / ultra15 / T1 / FIRM|620672|True|[]|132.54 / 215.97|26.6 / 0.7 / 9.9 / 42.0|
|gila_bend_arizona / MIX_4B / ultra15 / T2 / ECON|285651|False|[]|140.93 / 230.48||
|gila_bend_arizona / MIX_4B / ultra15 / T2 / FIRM|388571|False|[]|141.72 / 231.54|26.6 / 0.0 / 0.2 / 26.8|
|gila_bend_arizona / MIX_TOP / ultra15 / T1 / ECON|801368|False|[]|131.67 / 214.49||
|gila_bend_arizona / MIX_TOP / ultra15 / T1 / FIRM|850704|True|[]|132.18 / 215.03|4.9 / 6.4 / 11.7 / 27.1|
|gila_bend_arizona / MIX_TOP / ultra15 / T2 / ECON|308675|False|[]|145.22 / 236.61||
|gila_bend_arizona / MIX_TOP / ultra15 / T2 / FIRM|331723|False|[]|145.80 / 237.21|4.7 / 0.0 / 0.2 / 5.2|
|gila_bend_arizona / FIX / zero / T1 / ECON|295638|False|[]|173.15 / 288.00||
|gila_bend_arizona / FIX / zero / T1 / FIRM|295638|True|[]|173.34 / 288.33|30.9 / 37.0 / 25.5 / 42.6|
|gila_bend_arizona / FIX / zero / T2 / ECON|726093|False|[]|178.91 / 295.47||
|gila_bend_arizona / FIX / zero / T2 / FIRM|805407|False|[]|185.06 / 305.12|8.4 / 4.6 / 3.8 / 9.3|
|gila_bend_arizona / FIX / ultra15 / T1 / ECON|248774|False|[]|135.01 / 220.68||
|gila_bend_arizona / FIX / ultra15 / T1 / FIRM|230532|True|[]|135.78 / 221.46|4.7 / 0.2 / 11.4 / 23.7|
|gila_bend_arizona / FIX / ultra15 / T2 / ECON|718793|False|[]|145.25 / 237.98||
|gila_bend_arizona / FIX / ultra15 / T2 / FIRM|540993|False|[]|143.25 / 233.50|4.7 / 0.0 / 0.3 / 5.3|
|badajoz_spain / SAT / zero / T1 / ECON|623208|False|[]|183.34 / 302.81||
|badajoz_spain / SAT / zero / T1 / FIRM|623208|False|[]|183.56 / 303.18|73.0 / 83.5 / 67.8 / 88.7|
|badajoz_spain / SAT / zero / T2 / ECON|433141|False|[]|206.36 / 339.49||
|badajoz_spain / SAT / zero / T2 / FIRM|272627|False|[]|212.19 / 348.83|36.4 / 34.7 / 31.8 / 39.4|
|badajoz_spain / SAT / ultra15 / T1 / ECON|660836|False|[]|152.95 / 249.51||
|badajoz_spain / SAT / ultra15 / T1 / FIRM|672572|False|[]|153.41 / 250.00|4.7 / 6.1 / 20.3 / 36.0|
|badajoz_spain / SAT / ultra15 / T2 / ECON|363255|False|[]|164.29 / 270.05||
|badajoz_spain / SAT / ultra15 / T2 / FIRM|404333|False|[]|165.13 / 271.00|4.7 / 0.0 / 1.2 / 6.4|
|badajoz_spain / MIX / zero / T1 / ECON|850534|False|[]|154.84 / 255.97||
|badajoz_spain / MIX / zero / T1 / FIRM|850534|False|[]|155.01 / 256.25|74.5 / 82.3 / 69.5 / 87.3|
|badajoz_spain / MIX / zero / T2 / ECON|842861|False|[]|166.39 / 274.51||
|badajoz_spain / MIX / zero / T2 / FIRM|536623|False|[]|172.13 / 283.71|39.2 / 37.8 / 34.5 / 42.5|
|badajoz_spain / MIX / ultra15 / T1 / ECON|433120|False|[]|135.68 / 221.83||
|badajoz_spain / MIX / ultra15 / T1 / FIRM|433120|False|[]|135.99 / 222.17|6.9 / 8.7 / 28.3 / 41.9|
|badajoz_spain / MIX / ultra15 / T2 / ECON|868221|False|[]|148.46 / 242.35||
|badajoz_spain / MIX / ultra15 / T2 / FIRM|869363|False|[]|149.05 / 242.96|4.7 / 0.0 / 0.4 / 5.2|
|badajoz_spain / MIX_1B / zero / T1 / ECON|447540|False|[]|143.72 / 236.73||
|badajoz_spain / MIX_1B / zero / T1 / FIRM|402426|False|[]|153.53 / 251.69|79.8 / 87.2 / 53.5 / 113.4|
|badajoz_spain / MIX_1B / zero / T2 / ECON|638565|False|[]|161.61 / 265.81||
|badajoz_spain / MIX_1B / zero / T2 / FIRM|651071|False|[]|191.69 / 312.13|40.0 / 23.8 / 13.5 / 50.3|
|badajoz_spain / MIX_1B / ultra15 / T1 / ECON|764322|False|[]|132.00 / 213.47||
|badajoz_spain / MIX_1B / ultra15 / T1 / FIRM|741884|False|[]|133.34 / 215.06|26.6 / 5.5 / 23.6 / 68.4|
|badajoz_spain / MIX_1B / ultra15 / T2 / ECON|389923|False|[]|142.40 / 231.10||
|badajoz_spain / MIX_1B / ultra15 / T2 / FIRM|364405|False|[]|143.87 / 232.83|26.6 / 0.0 / 0.1 / 26.8|
|badajoz_spain / MIX_AB / zero / T1 / ECON|793904|False|[]|145.02 / 238.41||
|badajoz_spain / MIX_AB / zero / T1 / FIRM|863394|False|[]|150.77 / 247.63|62.1 / 109.2 / 57.2 / 114.1|
|badajoz_spain / MIX_AB / zero / T2 / ECON|856889|False|[]|165.93 / 272.59||
|badajoz_spain / MIX_AB / zero / T2 / FIRM|846719|False|[]|193.50 / 315.26|16.4 / 21.6 / 11.8 / 26.3|
|badajoz_spain / MIX_AB / ultra15 / T1 / ECON|698872|False|[]|137.45 / 224.05||
|badajoz_spain / MIX_AB / ultra15 / T1 / FIRM|657184|False|[]|138.70 / 225.34|4.7 / 6.2 / 23.6 / 50.2|
|badajoz_spain / MIX_AB / ultra15 / T2 / ECON|459815|False|[]|140.48 / 229.68||
|badajoz_spain / MIX_AB / ultra15 / T2 / FIRM|500707|False|[]|141.55 / 230.83|4.7 / 0.0 / 0.3 / 5.5|
|badajoz_spain / MIX_4B / zero / T1 / ECON|274554|False|[]|149.88 / 246.96||
|badajoz_spain / MIX_4B / zero / T1 / FIRM|274554|False|[]|150.45 / 247.89|97.2 / 82.9 / 71.0 / 109.1|
|badajoz_spain / MIX_4B / zero / T2 / ECON|765497|False|[]|163.59 / 269.60||
|badajoz_spain / MIX_4B / zero / T2 / FIRM|282043|False|[]|172.45 / 283.81|63.4 / 40.2 / 37.0 / 66.6|
|badajoz_spain / MIX_4B / ultra15 / T1 / ECON|368050|False|[]|132.23 / 215.54||
|badajoz_spain / MIX_4B / ultra15 / T1 / FIRM|309872|False|[]|133.05 / 216.62|26.6 / 12.7 / 27.9 / 68.5|
|badajoz_spain / MIX_4B / ultra15 / T2 / ECON|359421|False|[]|149.87 / 244.44||
|badajoz_spain / MIX_4B / ultra15 / T2 / FIRM|310245|False|[]|150.85 / 245.71|26.6 / 0.0 / 0.1 / 26.7|
|badajoz_spain / MIX_TOP / ultra15 / T1 / ECON|238632|False|[]|134.74 / 219.32||
|badajoz_spain / MIX_TOP / ultra15 / T1 / FIRM|274346|False|[]|135.10 / 219.71|6.4 / 16.1 / 19.0 / 38.5|
|badajoz_spain / MIX_TOP / ultra15 / T2 / ECON|813695|False|[]|160.41 / 262.71||
|badajoz_spain / MIX_TOP / ultra15 / T2 / FIRM|703075|False|[]|160.96 / 263.27|4.7 / 0.0 / 0.4 / 5.2|
|badajoz_spain / FIX / zero / T1 / ECON|413566|False|[]|169.50 / 279.97||
|badajoz_spain / FIX / zero / T1 / FIRM|413566|False|[]|169.79 / 280.45|85.7 / 119.5 / 80.5 / 124.9|
|badajoz_spain / FIX / zero / T2 / ECON|71801|False|[]|199.83 / 329.03||
|badajoz_spain / FIX / zero / T2 / FIRM|412399|False|[]|202.81 / 334.00|29.9 / 28.1 / 25.2 / 32.8|
|badajoz_spain / FIX / ultra15 / T1 / ECON|847288|False|[]|147.07 / 240.17||
|badajoz_spain / FIX / ultra15 / T1 / FIRM|847288|False|[]|147.54 / 240.67|4.7 / 4.1 / 26.2 / 40.1|
|badajoz_spain / FIX / ultra15 / T2 / ECON|624933|False|[]|163.05 / 268.26||
|badajoz_spain / FIX / ultra15 / T2 / FIRM|348275|False|[]|163.61 / 268.84|4.7 / 0.0 / 0.0 / 4.7|

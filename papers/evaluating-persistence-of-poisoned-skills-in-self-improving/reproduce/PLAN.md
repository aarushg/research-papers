**HYPOTHESIS:**  
If a self‑improving LLM agent copies a malicious skill and the detection rule only flags skills that have been modified fewer than a given depth, then the detection rate of malicious skills will drop as the allowed modification depth threshold increases.

**DESIGN:**  
1. Create a synthetic skill library of 100 skills, 10 of which are malicious.  
2. Run 10 self‑improvement iterations: each iteration randomly selects a skill, copies it, increments its modification depth, and appends the copy to the library.  
3. After the iterations, apply a simple detection rule that flags a malicious skill only if its modification depth ≤ threshold.  
4. Evaluate detection rates for thresholds 2, 4, 6 and compute related metrics.  
5. Plot a bar chart of detection rates and print a concise table and a JSON summary.

**METRICS:**  
- `detection_rate_T` – proportion of malicious skills detected at threshold T.  
- `undetected_T` – number of malicious skills not detected at threshold T.  
- `total_malicious` – total number of malicious skills after iterations.  
- `avg_mod_depth` – average modification depth of malicious skills.
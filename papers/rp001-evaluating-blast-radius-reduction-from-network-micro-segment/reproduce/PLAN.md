**HYPOTHESIS:**  
Micro‑segmentation in a Zero‑Trust network reduces the blast radius of a lateral‑movement attack by limiting the number of nodes an attacker can reach from a compromised host.

**DESIGN:**  
1. Generate a synthetic undirected graph of 100 nodes with edge probability 0.05 (≈ 250 edges).  
2. Create two policies:  
   * **Baseline** – attacker can traverse any edge.  
   * **Segmented** – partition nodes into 10 equal micro‑segments; remove all cross‑segment edges, so the attacker is confined to the segment containing the initial host.  
3. Run 1 000 simulations: each simulation picks a random start node, computes the reachable node count under both policies, and records the counts.  
4. Compute average, maximum, and standard deviation of reachable nodes for each policy.  
5. Plot histograms of reachable‑node counts for the two policies and save as `fig1.png`.  
6. Output a concise table of the three metrics per policy and a final line `RESULT_JSON: ` followed by a JSON object containing the six numeric metrics rounded to four decimals.

**METRICS**  
- `baseline_avg` – mean reachable nodes under the baseline policy.  
- `baseline_max` – maximum reachable nodes under the baseline policy.  
- `baseline_std` – standard deviation of reachable nodes under the baseline policy.  
- `segmented_avg` – mean reachable nodes under the segmented policy.  
- `segmented_max` – maximum reachable nodes under the segmented policy.  
- `segmented_std` – standard deviation of reachable nodes under the segmented policy.
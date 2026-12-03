import numpy as np
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json

# ---------- Setup ----------
np.random.seed(42)
num_nodes = 100
edge_prob = 0.05
num_segments = 10
segment_size = num_nodes // num_segments
num_trials = 1000

# Generate synthetic graph
G = nx.fast_gnp_random_graph(num_nodes, edge_prob, seed=42)

# Create segmented graph by removing cross‑segment edges
segmented_edges = [(u, v) for u, v in G.edges()
                   if (u // segment_size) == (v // segment_size)]
G_seg = nx.Graph()
G_seg.add_nodes_from(G.nodes())
G_seg.add_edges_from(segmented_edges)

# ---------- Simulation ----------
baseline_counts = []
segmented_counts = []

for _ in range(num_trials):
    start = np.random.randint(num_nodes)
    # Baseline reachable nodes
    reachable_baseline = nx.single_source_shortest_path_length(G, start)
    baseline_counts.append(len(reachable_baseline))
    # Segmented reachable nodes
    reachable_segmented = nx.single_source_shortest_path_length(G_seg, start)
    segmented_counts.append(len(reachable_segmented))

# ---------- Metrics ----------
def stats(data):
    arr = np.array(data, dtype=float)
    return float(arr.mean()), float(arr.max()), float(arr.std(ddof=0))

baseline_avg, baseline_max, baseline_std = stats(baseline_counts)
segmented_avg, segmented_max, segmented_std = stats(segmented_counts)

# ---------- Output Table ----------
print(f"{'Policy':<10}{'Avg Reachable':>15}{'Max Reachable':>15}{'Std Dev':>10}")
print(f"{'Baseline':<10}{baseline_avg:15.2f}{baseline_max:15.2f}{baseline_std:10.2f}")
print(f"{'Segmented':<10}{segmented_avg:15.2f}{segmented_max:15.2f}{segmented_std:10.2f}")

# ---------- Plot ----------
plt.figure(figsize=(8, 4))
plt.hist(baseline_counts, bins=range(0, max(baseline_counts)+2), alpha=0.5, label='Baseline')
plt.hist(segmented_counts, bins=range(0, max(segmented_counts)+2), alpha=0.5, label='Segmented')
plt.xlabel('Reachable Nodes')
plt.ylabel('Frequency')
plt.title('Blast Radius Distribution')
plt.legend()
plt.tight_layout()
plt.savefig('fig1.png')

# ---------- RESULT_JSON ----------
metrics = {
    "baseline_avg": round(baseline_avg, 4),
    "baseline_max": round(baseline_max, 4),
    "baseline_std": round(baseline_std, 4),
    "segmented_avg": round(segmented_avg, 4),
    "segmented_max": round(segmented_max, 4),
    "segmented_std": round(segmented_std, 4)
}
print("RESULT_JSON: " + json.dumps(metrics, separators=(',', ':')))

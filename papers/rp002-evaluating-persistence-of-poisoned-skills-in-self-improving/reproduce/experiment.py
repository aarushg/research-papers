import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json

# ---------- Setup ----------
np.random.seed(42)

# Initial skill library
num_skills = 100
malicious_ratio = 0.10
num_malicious = int(num_skills * malicious_ratio)

# Each skill is represented as a dict
skills = []
for i in range(num_skills):
    skills.append({
        'id': i,
        'malicious': i < num_malicious,  # first 10 are malicious
        'mod_depth': 0
    })

# ---------- Self‑improvement iterations ----------
iterations = 10
for _ in range(iterations):
    # Randomly pick a skill to copy
    idx = np.random.randint(len(skills))
    src = skills[idx]
    # Create a copy with increased modification depth
    new_skill = {
        'id': len(skills),
        'malicious': src['malicious'],
        'mod_depth': src['mod_depth'] + 1
    }
    skills.append(new_skill)

# ---------- Detection evaluation ----------
thresholds = [2, 4, 6]
results = {}
malicious_skills = [s for s in skills if s['malicious']]
total_malicious = len(malicious_skills)
avg_mod_depth = np.mean([s['mod_depth'] for s in malicious_skills]) if malicious_skills else 0.0

for T in thresholds:
    detected = [s for s in malicious_skills if s['mod_depth'] <= T]
    detection_rate = len(detected) / total_malicious if total_malicious else 0.0
    undetected = total_malicious - len(detected)
    results[T] = {
        'detection_rate': detection_rate,
        'undetected': undetected
    }

# ---------- Output table ----------
table_data = []
for T in thresholds:
    table_data.append({
        'Threshold': T,
        'Detection Rate': f"{results[T]['detection_rate']:.4f}",
        'Undetected Count': results[T]['undetected']
    })
df = pd.DataFrame(table_data)
print(df.to_string(index=False))

# ---------- Plot ----------
fig, ax = plt.subplots(figsize=(6,4))
rates = [results[T]['detection_rate'] for T in thresholds]
ax.bar([str(T) for T in thresholds], rates, color='skyblue')
ax.set_xlabel('Modification Depth Threshold')
ax.set_ylabel('Detection Rate')
ax.set_ylim(0, 1)
ax.set_title('Detection Rate vs Threshold')
plt.tight_layout()
plt.savefig('fig1.png')

# ---------- JSON summary ----------
summary = {
    'detection_rate_2': round(results[2]['detection_rate'], 4),
    'detection_rate_4': round(results[4]['detection_rate'], 4),
    'detection_rate_6': round(results[6]['detection_rate'], 4),
    'undetected_2': results[2]['undetected'],
    'undetected_4': results[4]['undetected'],
    'undetected_6': results[6]['undetected'],
    'total_malicious': total_malicious,
    'avg_mod_depth': round(avg_mod_depth, 4)
}
print(f"RESULT_JSON: {json.dumps(summary)}")

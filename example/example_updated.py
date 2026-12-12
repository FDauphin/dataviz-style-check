# Updated figure code for example.png (dataviz-style-check fixes applied).
#
# Self-contained: the data is simulated in this script, so nothing else is expected.
# Changes to the data lines: a fixed seed was added so the figure is reproducible
# (the original had no seed, so the points differ from example.png).
#
# Placeholders to confirm: none (the source line names the simulation).

import numpy as np
import matplotlib.pyplot as plt

OUT = 'example_updated.png'

np.random.seed(0)
x = np.arange(100)
y = x + 10 * np.random.standard_normal(100)

# Original figure
plt.scatter(x, y)

# Updated figure
fig, ax = plt.subplots(figsize=(8, 5.5), dpi=200)

# Outlined, semi-transparent points so overlap in the dense middle stays visible
ax.scatter(x, y, s=36, color='#1f77b4', alpha=0.6, edgecolor='#1f77b4', linewidth=0.8)

ax.set_xlabel("x (observation number, 0 to 99)", fontsize=12)
ax.set_ylabel("y (simulated value, arbitrary units)", fontsize=12)
ax.tick_params(labelsize=11)

# Light grid, no top/right frame
ax.grid(color='#dddddd', linewidth=0.8)
ax.set_axisbelow(True)
for side in ('top', 'right'):
    ax.spines[side].set_visible(False)

fig.tight_layout(rect=(0, 0.08, 1, 0.80))
left = ax.get_position().x0

# Title (finding), subtitle (what is shown), note and source, left-aligned to the plot
fig.text(left, 0.97, "y rises about one-for-one with x, with scatter of about 10 units",
         ha='left', va='top', fontsize=15, fontweight='bold')
fig.text(left, 0.90, "Each point is one of 100 simulated observations: y = x + random noise\n"
         "(normal, standard deviation 10). Arbitrary units.",
         ha='left', va='top', fontsize=11, color='#444444', linespacing=1.3)
fig.text(left, 0.012,
         "Note: n = 100; random seed 0.\n"
         "Source: Simulated data (NumPy random normal noise); authors' analysis.",
         fontsize=9, color='#444444', ha='left', va='bottom')

fig.savefig(OUT)

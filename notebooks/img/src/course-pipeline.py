# Draws ../Illustrations-SDSAI-07_Course-Pipeline.svg. Course summary: every stage from question to clinic,
# the decision each stage leaves to you, and the session or talk that covered it.
# A diagram, no data. Run from anywhere: python course-pipeline.py
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "sdsai"  # stable ids, so a re-run gives an identical file
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(13, 5.6))
ax.set_xlim(0, 13)
ax.set_ylim(0, 6.2)
ax.axis('off')

GREY = '#444444'
BLUE = '#0000cd'
W, GAP, X0 = 1.55, 0.3, 0.2
BOX_Y, BOX_H = 3.3, 0.9

# Stage, fill colour, the decisions it leaves to you
stages = [
    ('Clinical\nquestion', '#eeeeee', 'Who is it for?\nWhat would a\nprediction change?'),
    ('Cohort\nand label', '#eeeeee', 'What is one row?\nWhat exactly is\nthe label?'),
    ('Feature\ntable', '#eeeeee', 'Known at the\nprediction time?\nMissing why?'),
    ('Split by\npatient', '#eeeeee', 'Patients, not rows.\nBy time or site,\nto test transport'),
    ('Fit and\ncompare', '#dbe4f5', 'Impute, scale, model:\ntraining rows only.\nTune by cross-validation'),
    ('Test\nonce', '#f5d6d6', 'Baseline, AUC,\nthreshold, calibration'),
    ('Deploy and\nmonitor', '#f5e6c8', 'Drift, explanation,\nregulation'),
]

def x_of(i):
    return X0 + i * (W + GAP)

for i, (name, colour, decisions) in enumerate(stages):
    x = x_of(i)
    ax.add_patch(FancyBboxPatch((x, BOX_Y), W, BOX_H, boxstyle='round,pad=0.05', facecolor=colour, edgecolor=GREY))
    ax.text(x + W / 2, BOX_Y + BOX_H / 2, name, ha='center', va='center', fontsize=11)
    ax.text(x + W / 2, BOX_Y - 0.25, decisions, ha='center', va='top', fontsize=8.5, color='#555555')
    if i:
        ax.annotate('', xy=(x - 0.03, BOX_Y + BOX_H / 2), xytext=(x - GAP + 0.03, BOX_Y + BOX_H / 2),
                    arrowprops=dict(arrowstyle='->', color=GREY))

# Which session covered which stages: a bracket above the boxes
def bracket(i0, i1, text, y=4.55):
    xa, xb = x_of(i0), x_of(i1) + W
    ax.plot([xa, xa, xb, xb], [y - 0.12, y, y, y - 0.12], color=BLUE, lw=1)
    ax.text((xa + xb) / 2, y + 0.1, text, ha='center', va='bottom', fontsize=9, color=BLUE)

bracket(0, 1, 'Accessing and Exploring\nClinical Data')
bracket(2, 2, 'ML Foundations and\nData Preparation')
bracket(3, 5, 'Supervised Learning')
bracket(4, 4, 'Neural Networks\nEnsemble Methods', y=5.35)

# The talks, under the stage each belongs to
ax.plot([X0, x_of(6) + W], [2.2, 2.2], color='#bbbbbb', lw=0.8, ls='--')
ax.text(X0, 2.12, 'Student talks', ha='left', va='top', fontsize=8.5, color=BLUE)
talks = {0: 'Causal inference', 4: 'Distance functions', 6: 'Epic sepsis model\nExplainable AI\nSoftware as a\nmedical device'}
for i, text in talks.items():
    ax.text(x_of(i) + W / 2, 1.8, text, ha='center', va='top', fontsize=8.5, color=BLUE, style='italic')

# The tools under every stage
ax.add_patch(FancyBboxPatch((X0, 0.15), x_of(6) + W - X0, 0.4, boxstyle='round,pad=0.05', facecolor='white', edgecolor='#999999'))
ax.text(6.5, 0.35, 'Programming for Data Science and AI  ·  Manipulating and Visualising Data: Python, pandas and plots at every step',
        ha='center', va='center', fontsize=9, color='#555555')

out = Path(__file__).resolve().parent.parent / 'Illustrations-SDSAI-07_Course-Pipeline.svg'
fig.savefig(out, bbox_inches='tight')
print(f'wrote {out}')

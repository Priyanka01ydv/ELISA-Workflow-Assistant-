import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

st.set_page_config(page_title="ELISA Workflow Assistant", page_icon="🧪", layout="wide")

st.title("🧪 Digital ELISA Workflow Assistant")
st.write("Design, simulate, and visualize your ELISA experiment 💜")

# Sidebar Inputs
st.sidebar.header("Experiment Setup")
num_samples = st.sidebar.number_input("Number of Samples", min_value=1, max_value=80, value=8)
replicates = st.sidebar.selectbox("Replicates per Sample", [1, 2, 3], index=1)
include_controls = st.sidebar.checkbox("Include Positive & Negative Controls", value=True)
incubation_time = st.sidebar.slider("Incubation Time (minutes)", 10, 120, 30)
wash_cycles = st.sidebar.number_input("Number of Wash Cycles", min_value=1, max_value=10, value=3)

st.header("📋 Protocol Steps")
st.markdown(f"""
1. Add samples and standards to wells (x{replicates} replicates each).  
2. Incubate for **{incubation_time} minutes**.  
3. Wash plate **{wash_cycles} times**.  
4. Add detection antibody.  
5. Wash again, add substrate, incubate.  
6. Stop reaction and read absorbance at 450 nm.  
""")

# --- Plate Layout Generation ---
rows = list("ABCDEFGH")
cols = list(range(1, 13))
plate = np.full((8, 12), "", dtype=object)

# Assign samples
sample_counter = 1
for r in range(8):
    for c in range(12):
        if sample_counter <= num_samples * replicates:
            plate[r, c] = f"S{(sample_counter-1)//replicates + 1}"
            sample_counter += 1

# Assign controls
if include_controls:
    plate[0, -2] = "PC"  # Positive Control
    plate[0, -1] = "NC"  # Negative Control

# --- Plot Plate ---
st.header("🔬 96-well Plate Layout")

fig, ax = plt.subplots(figsize=(10, 6))
ax.set_title("96-well Plate Layout", fontsize=16, fontweight="bold")

for r in range(8):
    for c in range(12):
        well = plate[r, c]
        if "S" in str(well):
            color = "#9b59b6"  # purple for samples
        elif well == "PC":
            color = "#2ecc71"  # green for positive control
        elif well == "NC":
            color = "#e74c3c"  # red for negative control
        else:
            color = "white"
        
        rect = plt.Rectangle((c, r), 1, 1, facecolor=color, edgecolor="black")
        ax.add_patch(rect)
        ax.text(c+0.5, r+0.5, str(well), ha="center", va="center", fontsize=8)

ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.set_xticks(np.arange(12)+0.5)
ax.set_yticks(np.arange(8)+0.5)
ax.set_xticklabels(cols)
ax.set_yticklabels(rows)
ax.invert_yaxis()
ax.set_aspect("equal")
ax.axis("off")

st.pyplot(fig)

# --- Download Plate Layout ---
st.subheader("📥 Download Plate Layout")
df = pd.DataFrame(plate, index=rows, columns=cols)
csv = df.to_csv(index=True)

st.download_button(
    label="Download Plate Layout as CSV",
    data=csv,
    file_name="ELISA_plate_layout.csv",
    mime="text/csv"
)

st.success("✅ ELISA Workflow & Plate Layout ready!")

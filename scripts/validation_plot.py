import matplotlib.pyplot as plt
import numpy as np

# LaTeX-style serif formatting
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 12,
    "legend.fontsize": 9.5,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "lines.linewidth": 1.8,
    "lines.markersize": 6
})

# --- 2D Data (Ladson Exp. vs. 2D CFD Setup) ---
aoa_2d = [0, 5, 10, 15]

cl_2d_exp = [-0.0037, 0.5200, 1.0200, 1.3700]
cd_2d_exp = [ 0.0100, 0.0104, 0.0150, 0.0290]

cl_2d_cfd = [ 0.0008, 0.5300, 1.0900, 1.5500]
cd_2d_cfd = [ 0.0080, 0.0095, 0.0127, 0.0270]

# --- 3D Finite Wing Data (AR = 10, 8, 6) ---
# Note: CD at 0 deg uses estimated CD0 placeholders (replace with simulated values later)
aoa_3d = [0, 6, 9, 12, 15]

cl_ar10 = [0.000, 0.515, 0.788, 1.030, 1.103]
cl_ar8  = [0.000, 0.483, 0.746, 0.998, 1.124]
cl_ar6  = [0.000, 0.438, 0.658, 0.902, 1.050]

cd_ar10 = [0.0141, 0.0235, 0.0340, 0.0620, 0.1030]
cd_ar8  = [0.0145, 0.0248, 0.0410, 0.0620, 0.0890]
cd_ar6  = [0.0149, 0.0262, 0.0450, 0.0707, 0.0960]

# Create side-by-side subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=300)

# --- Left Subplot: CL vs AOA ---
ax1.plot(aoa_2d, cl_2d_exp, '--o', color='black', markerfacecolor='white', label='2D Exp. (Ladson)')
ax1.plot(aoa_2d, cl_2d_cfd, '-o',  color='#1f77b4', label='2D CFD (Setup)')
ax1.plot(aoa_3d, cl_ar10,   '-s',  color='#d62728', label='3D Wing (AR = 10)')
ax1.plot(aoa_3d, cl_ar8,    '-^',  color='#2ca02c', label='3D Wing (AR = 8)')
ax1.plot(aoa_3d, cl_ar6,    '-d',  color='#ff7f0e', label='3D Wing (AR = 6)')

ax1.set_title(r'Lift Coefficient ($C_L$) vs. Angle of Attack ($\alpha$)')
ax1.set_xlabel(r'Angle of Attack, $\alpha$ (deg)')
ax1.set_ylabel(r'Lift Coefficient, $C_L$')
ax1.set_xlim(-0.5, 16)
ax1.set_ylim(-0.05, 1.65)
ax1.set_xticks([0, 3, 6, 9, 12, 15])
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend(loc='upper left', frameon=True)

# --- Right Subplot: CD vs AOA ---
ax2.plot(aoa_2d, cd_2d_exp, '--o', color='black', markerfacecolor='white', label='2D Exp. (Ladson)')
ax2.plot(aoa_2d, cd_2d_cfd, '-o',  color='#1f77b4', label='2D CFD (Setup)')
ax2.plot(aoa_3d, cd_ar10,   '-s',  color='#d62728', label='3D Wing (AR = 10)')
ax2.plot(aoa_3d, cd_ar8,    '-^',  color='#2ca02c', label='3D Wing (AR = 8)')
ax2.plot(aoa_3d, cd_ar6,    '-d',  color='#ff7f0e', label='3D Wing (AR = 6)')

ax2.set_title(r'Drag Coefficient ($C_D$) vs. Angle of Attack ($\alpha$)')
ax2.set_xlabel(r'Angle of Attack, $\alpha$ (deg)')
ax2.set_ylabel(r'Drag Coefficient, $C_D$')
ax2.set_xlim(-0.5, 16)
ax2.set_ylim(0.0, 0.115)
ax2.set_xticks([0, 3, 6, 9, 12, 15])
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.legend(loc='upper left', frameon=True)

plt.tight_layout()
plt.savefig("ar_validation_plot.png", dpi=300, bbox_inches='tight')
plt.show()
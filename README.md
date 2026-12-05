
# Aerodynamic Investigation & Validation of a 65° Swept Delta Wing (OpenFOAM)

**Steady-RANS ($k\text{--}\omega$ SST) CFD workflow validation, open-source mesher benchmarking, and root-cause diagnosis of sharp vs. blunt leading-edge vortex aerodynamics.**


---

## 1. Project Overview
This project investigates the low-speed aerodynamic characteristics of a $65^\circ$ swept delta wing using OpenFOAM. Initial steady-RANS simulations on a zero-radius sharp leading-edge wing (NASA TM-4645) revealed a counter-intuitive anomaly: lift was severely underpredicted at low angles of attack ($-30.4$ % at $\alpha = 6^\circ$), yet matched wind-tunnel data within $1\text{--}2.5\$ % at high angles of attack ($\alpha = 24^\circ\text{--}36^\circ$).

To isolate whether this error stemmed from the solver setup or the geometry, a three-stage investigative workflow was executed:
1. **Canonical Setup Validation:** Explored `snappyHexMesh`, SALOME (NETGEN), and `cfMesh` on a 2D NACA 0012 airfoil (vs. Ladson experimental data) and 3D finite wings ($\text{AR} = 6, 8, 10$ vs. Prandtl's Lifting-Line Theory), complete with 3D Richardson Extrapolation and GCI.
2. **Blunt vs. Sharp Leading-Edge Isolation:** Applied the validated setup to an alternate $65^\circ$ delta wing with a finite $0.01\text{ in}$ blunt edge (University of Kansas benchmark), achieving **0--2% $C_L$ accuracy** across $\alpha = 3^\circ\text{--}24^\circ$.
3. **Root-Cause Diagnosis:** Used spanwise $C_p$ comparisons to trace the sharp-edge suction-peak loss. Potential reasons could be faceting of sharp leading edge due to mesh or action of filters like limited at non orthogonal cells and skewed cells near the leading edge. 

---

## 2. Key Results

### Canonical 3D Grid Independence ($\text{AR} = 10$, $\alpha = 9^\circ$)
* **Refinement:** 1.8M $\rightarrow$ 4.9M $\rightarrow$ 8.2M cells (plus a 6.6M wall-resolved $y^+ = 1.2$ check).
* **Discretization Uncertainty:** $\text{GCI}_{\text{fine}}^{21} = 3.62\%$ ($C_L$) and $3.11\%$ ($C_D$).

### Sharp vs. Blunt Leading-Edge Delta Wing Verification
| AOA ($\alpha$) | Sharp LE ($R_{\text{LE}} = 0$) $C_L$ Error | Blunt LE ($0.01\text{ in}$) $C_L$ Error | Blunt LE $C_D$ Error |
| :---: | :---: | :---: | :---: |
| $3^\circ$ | $-42.67\%$ | $+0.12\%$ | $+7.02\%$ |
| $12^\circ$ | $-16.55\%$ | $0.00\%$ | $+4.24\%$ |
| $18^\circ$ | $-10.53\%$ | $+2.00\%$ | $+3.80\%$ |
| $24^\circ$ | $-0.67\%$ | $+0.97\%$ | $-0.26\%$ |
| $30^\circ$ | $+2.45\%$ | $-2.46\%$ | $-5.18\%$ |

---

## 3. Flow Physics & Diagnostic Visualizations

### Vortex Breakdown Progression for blunt leading edge case (Streamwise Vorticity Isosurfaces)
*Vorticity (Omega_x = 3000s^-1) isosurfaces at AOA = 18. 24 and 30 degrees, illustrating primary vortex core breakdown advancing upstream toward the apex. Also matches the Experimental observation that Vortex bursts near the Trailing edge at $\approx$ 19 degrees*
![Vortex Breakdown](images/vortex_breakdown.png)

### Sharp-Edge Suction-Peak Diagnosis ($C_p$ at $x/c = 0.40, 0.60$)
*Comparison of CFD vs. experimental upper-surface $C_p$ at $\alpha = 13^\circ$, for sharp leading edge case, showing underprediction of the primary vortex suction peak.*
![Sharp Edge Cp Comparison](images/sharp_cp_comparison.png)

### Canonical 2D/3D Validation & Mesh Progression
*Left: C_L and C_D vs. AOA matching Prandtl's Lifting-Line Theory.*
![Validation Plots](images/setup_validation_plots.png)

---

## 4. Open-Source Mesher Trade-offs
| Mesher | Strengths | Limitations |
| :--- | :--- | :--- |
| **`snappyHexMesh`** | Strict quality controls (`maxNonOrtho`, skewness); scriptable | Prism layers collapse on sharp leading/trailing edges |
| **SALOME (NETGEN)** | Reliable viscous-layer extrusion; fine cell-count control | Slow generation (~15--20 min for 4M cells); tet-mesh instability |
| **`cfMesh`** | 8--10$\times$ faster; robust inflation layers; script-driven | Octree staircasing on zero-radius edges; BL thickness capped by background cell size |

---

## 5. Repository Structure
```text
├── scripts/             # Python scripts for Cp extraction, and validation plots
├── docs/                # Full LaTeX report PDF
└── images/              # ParaView contours, meshes, and Matplotlib figures

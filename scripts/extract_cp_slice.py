"""Extract upper-surface spanwise Cp slice at x/c."""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.tri as mtri

XY_FILE = "postProcessing/wingCpSurface/750/delta_wing.xy"  # Set this as the address of your Cp file.
C0 = 0.2728         # Root chord [m]
ALPHA_DEG = 24    # CAD pitch angle [deg] (Put this 0 if you have rotated the airflow and not the CAD)
X_OVER_C = 0.4     # x/c value
SWEEP_DEG = 65.0   # Leading-edge sweep angle (deg)
N_POINTS = 250     # Number of interpolated points.
# ---------------------

data = np.loadtxt(XY_FILE, comments="#")
x, y, z, cp = data[:, 0], data[:, 1], data[:, 2], data[:, 3]
print(
    f"Loaded {len(data)} points | "
    f"x:[{x.min():.4f}, {x.max():.4f}]  "
    f"y:[{y.min():.4f}, {y.max():.4f}]  "
    f"z:[{z.min():.4f}, {z.max():.4f}]"
)

# Transform back to wing-body coordinates (apex at origin, nose-up about +Y)
a = np.radians(ALPHA_DEG)
x_body = x * np.cos(a) - z * np.sin(a)
z_body = x * np.sin(a) + z * np.cos(a)

x_target = X_OVER_C * C0
s_local = x_target / np.tan(np.radians(SWEEP_DEG))

# Keep upper-surface faces in a narrow strip around x_target for fast, exact 2D interpolation
# z_body > 0.05 * z_max excludes vertical blunt-edge faces right at the leading edge
strip = (np.abs(x_body - x_target) <= 0.03 * C0) & (z_body > 0.05 * z_body.max())
xs, ys, cps = x_body[strip], y[strip], cp[strip]

# Remove any duplicate (x, y) coordinates before triangulating
_, uniq_idx = np.unique(np.round(np.column_stack([xs, ys]), 7), axis=0, return_index=True)
xs, ys, cps = xs[uniq_idx], ys[uniq_idx], cps[uniq_idx]

tri = mtri.Triangulation(xs, ys)
interp = mtri.LinearTriInterpolator(tri, cps)

y_grid = np.linspace(ys.min(), s_local, N_POINTS)
cp_interp = interp(np.full_like(y_grid, x_target), y_grid)

valid = ~np.ma.getmaskarray(cp_interp)
y_sel = y_grid[valid]
cp_sel = np.asarray(cp_interp[valid], dtype=float)

out_csv = f"Cp_xc{int(X_OVER_C * 100):02d}_upper.csv"
out = np.column_stack([y_sel, y_sel / s_local, cp_sel])
np.savetxt(out_csv, out, delimiter=",", header="y_m,y_over_s,Cp", comments="")
print(f"Saved {len(y_sel)} interpolated points to {out_csv}")

if len(y_sel) > 0:
    out_png = f"Cp_xc{int(X_OVER_C * 100):02d}.png"
    plt.figure(figsize=(7, 4.5))
    plt.plot(y_sel / s_local, cp_sel, "-", lw=1.8)
    plt.gca().invert_yaxis()  # Suction peak (-Cp) upward
    plt.xlabel("y / s(x)")
    plt.ylabel("Cp")
    plt.title(f"Upper-Surface Cp at x/c = {X_OVER_C} (AOA = 30°)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(out_png, dpi=200)
    print(f"Saved plot to {out_png}")
else:
    print("No valid interpolated points—check C0, ALPHA_DEG, and printed bounds.")
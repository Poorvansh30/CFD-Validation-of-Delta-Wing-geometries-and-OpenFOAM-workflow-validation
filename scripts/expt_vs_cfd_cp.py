import numpy as np

# 1. Area under each curve over its own available y/s range
area_exp_raw = np.trapz(df_exp["Cp_half_model"], df_exp["y_over_s"])
area_cfd_raw = np.trapz(df_cfd["Cp"], df_cfd["y_over_s"])

# 2. Area over the common overlapping span [y_min, y_max] for an apples-to-apples comparison
y_min = max(df_exp["y_over_s"].min(), df_cfd["y_over_s"].min())
y_max = min(df_exp["y_over_s"].max(), df_cfd["y_over_s"].max())
y_common = np.linspace(y_min, y_max, 500)

cp_exp_common = np.interp(y_common, df_exp["y_over_s"], df_exp["Cp_half_model"])
cp_cfd_common = np.interp(y_common, df_cfd["y_over_s"], df_cfd["Cp"])

area_exp_common = np.trapz(cp_exp_common, y_common)
area_cfd_common = np.trapz(cp_cfd_common, y_common)

suction_diff_pct = (-area_cfd_common - (-area_exp_common)) / (-area_exp_common) * 100

print(f"Exp area  [{df_exp['y_over_s'].min():.3f}, {df_exp['y_over_s'].max():.3f}]: "
      f"int(Cp) d(y/s) = {area_exp_raw:.4f} | suction = {-area_exp_raw:.4f}")
print(f"CFD area  [{df_cfd['y_over_s'].min():.3f}, {df_cfd['y_over_s'].max():.3f}]: "
      f"int(Cp) d(y/s) = {area_cfd_raw:.4f} | suction = {-area_cfd_raw:.4f}")
print(f"Common span [{y_min:.3f}, {y_max:.3f}]:")
print(f"  Exp suction int(-Cp) d(y/s) = {-area_exp_common:.4f}")
print(f"  CFD suction int(-Cp) d(y/s) = {-area_cfd_common:.4f}")
print(f"  Suction area difference     = {suction_diff_pct:+.2f}%")
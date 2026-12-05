import matplotlib.pyplot as plt
import numpy as np

L = 1200.0 
P = np.array([67.5, 67.5, 67.5, 67.5, 91.0, 91.0])  #loads
d = np.array([0.0, 176.0, 340.0, 516.0, 680.0, 856.0])  
x = np.linspace(0.0, L, 400)
shifts = np.linspace(-d[-1], L, 500)

V_all = []
M_all = []

for s in shifts:
    x_loads = d + s
    on_bridge = (x_loads >= 0.0) & (x_loads <= L)
    if not np.any(on_bridge):
        continue

    P_active = P[on_bridge]
    x_active = x_loads[on_bridge]

    #reactions
    Rb = np.sum(P_active * x_active) / L
    Ra = np.sum(P_active) - Rb

    V_k = np.full_like(x, Ra)
    M_k = Ra * x

    for p_load, x_load in zip(P_active, x_active):
        mask = x > x_load
        V_k[mask] -= p_load
        M_k[mask] -= p_load * (x[mask] - x_load)

    V_all.append(V_k)
    M_all.append(M_k)

V_all = np.array(V_all)
M_all = np.array(M_all)

V_env_max = np.max(V_all, axis=0)
V_env_min = np.min(V_all, axis=0)
V_env_abs = abs(np.maximum(np.abs(V_env_max), np.abs(V_env_min)))
M_env_max = np.max(M_all, axis=0) / 1000.0  # kNmm
M_all_knmm = M_all / 1000.0

print(f"SFE: {np.max(V_env_abs):.2f} N")
print(f"BME: {np.max(M_env_max):.2f} kN·mm")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

ax1.plot(x, V_env_abs, "m-", linewidth=2.2, label="V_abs")
ax1.axhline(0, color="black", linewidth=1.2)
ax1.fill_between(x, 0, V_env_abs, color="m", alpha=0.15)
ax1.set_title("Shear Force Envelope")
ax1.set_ylabel("Shear Force (N)")
ax1.set_xlim(0, L)
ax1.legend(loc="upper right")
ax1.grid(True, linestyle="--", alpha=0.5)

ax2.plot(x, M_env_max, "b-", linewidth=2.2, label="M_max")
ax2.fill_between(x, 0, M_env_max, color="b", alpha=0.15)
ax2.axhline(0, color="black", linewidth=1.2)
ax2.set_title("Bending Moment Envelope")
ax2.set_ylabel("Bending Moment (kN·mm)")
ax2.set_xlabel("Position along span x (mm)")
ax2.set_xlim(0, L)
ax2.legend(loc="upper right")
ax2.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

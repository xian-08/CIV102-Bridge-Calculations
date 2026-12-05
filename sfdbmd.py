import matplotlib.pyplot as plt
import numpy as np

L = 1200.0
P = np.array([66.67, 66.67, 66.67, 66.67, 66.67, 66.67])
d = np.array([0.0, 176.0, 340.0, 516.0, 680.0, 856.0])

nx = 400
x = np.linspace(0, L, nx)

shifts = np.linspace(-d[-1], L, 300)

V_all = np.zeros((len(shifts), nx))
M_all = np.zeros((len(shifts), nx))

for k, s in enumerate(shifts):
    x_loads = d + s
    # filter out loads not on bridge
    on_bridge = (x_loads >= 0.0) & (x_loads <= L)

    P_active = P[on_bridge]
    x_active = x_loads[on_bridge]

    if len(P_active) == 0:
        continue

    # reactions
    Rb = np.sum(P_active * x_active) / L
    Ra = np.sum(P_active) - Rb

    V_k = np.full_like(x, Ra, dtype=float)
    M_k = (Ra * x) / 1000.0  # kN*mm

    for p_load, x_load in zip(P_active, x_active):
        # loop through each x
        for i, x_pos in enumerate(x):
            # only loads to the left of x
            if x_pos > x_load:
                V_k[i] = V_k[i] - p_load
                arm = x_pos - x_load
                M_k[i] = M_k[i] - (p_load * arm) / 1000.0

    V_all[k] = V_k
    M_all[k] = M_k

V_env_max = np.max(V_all, axis=0)
V_env_min = np.min(V_all, axis=0)

M_env_max = np.max(M_all, axis=0)

print("max shear pos:", np.max(V_env_max))
print("max shear neg:", np.min(V_env_min))
print("max moment:", np.max(M_env_max))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

for k in range(0, len(shifts), 15):
    ax1.plot(x, V_all[k], color="m", alpha=0.08, linewidth=0.8)
    ax2.plot(x, M_all[k], color="b", alpha=0.08, linewidth=0.8)

ax1.plot(x, V_env_max, "m-", linewidth=2.2, label="V_max")
ax1.plot(x, V_env_min, "m--", linewidth=2.2, label="V_min")
ax1.fill_between(x, V_env_min, V_env_max, color="m", alpha=0.15)
ax1.axhline(0, color="black", linewidth=1.2)
ax1.set_title("Shear Force Envelope")
ax1.set_ylabel("Shear Force (N)")
ax1.legend(loc="upper right")
ax1.grid(True, linestyle="--", alpha=0.5)

ax2.plot(x, M_env_max, "b-", linewidth=2.2, label="M_max")
ax2.fill_between(x, 0, M_env_max, color="b", alpha=0.15)
ax2.axhline(0, color="black", linewidth=1.2)
ax2.set_title("Bending Moment Envelope")
ax2.set_ylabel("Bending Moment (kN·mm)")
ax2.set_xlabel("x")
ax2.legend(loc="upper right")
ax2.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
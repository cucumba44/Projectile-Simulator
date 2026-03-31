import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


g    = 9.81   # m/s²
m    = 1.0    # kg
rho  = 1.225  # air density kg/m³
A    = 0.01   # cross-sectional area m²

def simulate(v0, angle_deg, Cd, dt=0.001):
    """
    Euler integration of projectile with quadratic drag.
    Returns arrays of x, y positions.
    """
    angle = np.radians(angle_deg)
    vx = v0 * np.cos(angle)
    vy = v0 * np.sin(angle)
    x, y = 0.0, 0.0

    xs, ys = [x], [y]

    while y >= 0 or len(xs) == 1:
        v    = np.sqrt(vx**2 + vy**2)
        drag = 0.5 * Cd * rho * A * v**2
        ax   = -drag * (vx / v) / m
        ay   = -g - drag * (vy / v) / m

        vx += ax * dt
        vy += ay * dt
        x  += vx * dt
        y  += vy * dt

        xs.append(x)
        ys.append(y)

        if y < 0:
            break

    return np.array(xs), np.array(ys)

def simulate_ideal(v0, angle_deg):
    """Analytical ideal trajectory (no drag)."""
    angle  = np.radians(angle_deg)
    vx     = v0 * np.cos(angle)
    vy     = v0 * np.sin(angle)
    t_land = 2 * vy / g
    t      = np.linspace(0, t_land, 1000)
    x      = vx * t
    y      = vy * t - 0.5 * g * t**2
    return x, y

def range_vs_angle(v0, Cd):
    """Compute range for all angles 1–89 degrees."""
    angles = np.arange(1, 90, 1)
    ranges_drag  = []
    ranges_ideal = []
    for a in angles:
        xd, _ = simulate(v0, a, Cd)
        xi, _ = simulate_ideal(v0, a)
        ranges_drag.append(xd[-1])
        ranges_ideal.append(xi[-1])
    return angles, np.array(ranges_drag), np.array(ranges_ideal)


V0_INIT    = 30.0
ANGLE_INIT = 45.0
CD_INIT    = 0.4


fig, axes = plt.subplots(1, 2, figsize=(13, 6))
fig.suptitle("Projectile Motion Simulator — with Aerodynamic Drag", fontsize=13, fontweight='bold')
plt.subplots_adjust(left=0.07, right=0.97, top=0.88, bottom=0.28, wspace=0.3)

ax_traj  = axes[0]
ax_range = axes[1]


ax_traj.set_title("Trajectory", fontsize=10)
ax_traj.set_xlabel("Horizontal distance (m)")
ax_traj.set_ylabel("Height (m)")
ax_traj.grid(True, alpha=0.3)
ax_traj.axhline(0, color='gray', linewidth=0.8)

line_drag,  = ax_traj.plot([], [], color='steelblue',  linewidth=2,   label='With drag')
line_ideal, = ax_traj.plot([], [], color='coral',      linewidth=1.5, linestyle='--', label='No drag (ideal)')
land_drag,  = ax_traj.plot([], [], 'o', color='steelblue', markersize=7)
land_ideal, = ax_traj.plot([], [], 'o', color='coral',     markersize=7)
info_text    = ax_traj.text(0.02, 0.96, '', transform=ax_traj.transAxes,
                             fontsize=9, verticalalignment='top', color='gray')
ax_traj.legend(fontsize=9, loc='upper right')


ax_range.set_title("Range vs Launch Angle", fontsize=10)
ax_range.set_xlabel("Launch angle (°)")
ax_range.set_ylabel("Range (m)")
ax_range.grid(True, alpha=0.3)

line_rd, = ax_range.plot([], [], color='steelblue', linewidth=2,   label='With drag')
line_ri, = ax_range.plot([], [], color='coral',     linewidth=1.5, linestyle='--', label='No drag')
opt_line  = ax_range.axvline(x=45, color='green', linewidth=1, linestyle=':', alpha=0.7, label='Current angle')
ax_range.legend(fontsize=9, loc='upper right')

ax_v0    = plt.axes([0.10, 0.14, 0.75, 0.03])
ax_ang   = plt.axes([0.10, 0.09, 0.75, 0.03])
ax_cd    = plt.axes([0.10, 0.04, 0.75, 0.03])

sl_v0    = Slider(ax_v0,  'Velocity (m/s)', 10,  80,   valinit=V0_INIT,    valstep=1)
sl_ang   = Slider(ax_ang, 'Angle (°)',       5,   85,   valinit=ANGLE_INIT, valstep=1)
sl_cd    = Slider(ax_cd,  'Drag coeff Cd',  0.0,  1.0,  valinit=CD_INIT,   valstep=0.05)

def update(val):
    v0    = sl_v0.val
    angle = sl_ang.val
    Cd    = sl_cd.val

    
    xd, yd = simulate(v0, angle, Cd)
    xi, yi = simulate_ideal(v0, angle)

    line_drag.set_data(xd, yd)
    line_ideal.set_data(xi, yi)
    land_drag.set_data([xd[-1]], [0])
    land_ideal.set_data([xi[-1]], [0])

    ax_traj.relim(); ax_traj.autoscale_view()

    range_loss = xi[-1] - xd[-1]
    info_text.set_text(
        f'Range with drag: {xd[-1]:.1f} m\n'
        f'Range ideal:     {xi[-1]:.1f} m\n'
        f'Lost to drag:    {range_loss:.1f} m  ({100*range_loss/xi[-1]:.0f}%)'
    )

    angles, rd, ri = range_vs_angle(v0, Cd)
    line_rd.set_data(angles, rd)
    line_ri.set_data(angles, ri)
    opt_line.set_xdata([angle])
    ax_range.relim(); ax_range.autoscale_view()

    fig.canvas.draw_idle()

sl_v0.on_changed(update)
sl_ang.on_changed(update)
sl_cd.on_changed(update)

update(None)
plt.show()

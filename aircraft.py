import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

def airdensity(h):
    return 1.225 * np.exp(-h / 8500)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
plt.subplots_adjust(bottom=0.30)

ax1 = axes[0]
ax2 = axes[1]

ax1.set_title("Morphing Wing - Top View")

ax1.plot([0, 10], [0, 0], linewidth=3)

sweep = 3

xwing = [3, 5, 7 + sweep, 6 + sweep, 3]
ywing = [0, 0, 2, 2, 0]

wingline, = ax1.plot(xwing, ywing, linewidth=2)

ax1.set_xlim(0, 15)
ax1.set_ylim(-1, 5)
ax1.set_aspect("equal")
ax1.grid(True)

x = np.linspace(0, 1, 300)

t = 0.20
m = 0
p = 0.4

yt = 5 * t * (
    0.2969 * np.sqrt(x)
    - 0.1260 * x
    - 0.3516 * x**2
    + 0.2843 * x**3
    - 0.1015 * x**4
)

yc = np.where(
    x < p,
    m / p**2 * (2 * p * x - x**2),
    m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2)
)

dyc_dx = np.where(
    x < p,
    2 * m / p**2 * (p - x),
    2 * m / (1 - p)**2 * (p - x)
)

theta = np.arctan(dyc_dx)

xu = x - yt * np.sin(theta)
yu = yc + yt * np.cos(theta)

xl = x + yt * np.sin(theta)
yl = yc - yt * np.cos(theta)

upper_line, = ax2.plot(xu, yu, linewidth=2)
lower_line, = ax2.plot(xl, yl, linewidth=2)

camber_line, = ax2.plot(x, yc, "--", linewidth=1)

ax2.plot([0, 1], [0, 0], ":", linewidth=1)

ax2.set_xlim(-0.05, 1.05)
ax2.set_ylim(-0.25, 0.25)

ax2.set_title("Airfoil Cross Section")
ax2.set_aspect("equal")
ax2.grid(True)

info_text = fig.text(0.85, 0.78, "", fontsize=10)

speed_ax = plt.axes([0.20, 0.15, 0.55, 0.03])

speed_slider = Slider(
    ax=speed_ax,
    label="Speed (km/h)",
    valmin=200,
    valmax=800,
    valinit=500
)

altitude_ax = plt.axes([0.20, 0.10, 0.55, 0.03])

altitude_slider = Slider(
    ax=altitude_ax,
    label="Altitude (m)",
    valmin=0,
    valmax=12000,
    valinit=5000
)

camber_ax = plt.axes([0.20, 0.05, 0.55, 0.03])

camber_slider = Slider(
    ax=camber_ax,
    label="Camber (%)",
    valmin=-5,
    valmax=5,
    valinit=0
)

def update(val):

    speed = speed_slider.val
    altitude = altitude_slider.val

    sweep_deg = 10 + (speed - 200) * (35 / 600)
    sweep = sweep_deg / 8

    x_wing = [3, 5, 7 + sweep, 6 + sweep, 3]
    y_wing = [0, 0, 2, 2, 0]

    wingline.set_data(x_wing, y_wing)

    t = 0.20 - (speed - 200) / 6000

    m = camber_slider.val / 100
    p = 0.4

    yt = 5 * t * (
        0.2969 * np.sqrt(x)
        - 0.1260 * x
        - 0.3516 * x**2
        + 0.2843 * x**3
        - 0.1015 * x**4
    )

    yc = np.where(
        x < p,
        m / p**2 * (2 * p * x - x**2),
        m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2)
    )

    dyc_dx = np.where(
        x < p,
        2 * m / p**2 * (p - x),
        2 * m / (1 - p)**2 * (p - x)
    )

    theta = np.arctan(dyc_dx)

    xu = x - yt * np.sin(theta)
    yu = yc + yt * np.cos(theta)

    xl = x + yt * np.sin(theta)
    yl = yc - yt * np.cos(theta)

    upper_line.set_data(xu, yu)
    lower_line.set_data(xl, yl)
    camber_line.set_data(x, yc)

    rho = airdensity(altitude)

    wing_area = 30
    V = speed / 3.6

    CL = 0.6 + t + 5 * m
    CD = 0.02 + sweep / 500

    lift = 0.5 * rho * V**2 * wing_area * CL
    drag = 0.5 * rho * V**2 * wing_area * CD

    info_text.set_text(
        f"Speed: {speed:.0f} km/h\n"
        f"Altitude: {altitude:.0f} m\n"
        f"Sweep: {sweep_deg:.1f}°\n"
        f"Thickness: {t:.3f}\n"
        f"Camber: {m*100:.1f}%\n"
        f"Density: {rho:.3f} kg/m³\n"
        f"Lift: {lift:,.0f} N\n"
        f"Drag: {drag:,.0f} N"
    )

    fig.canvas.draw_idle()

speed_slider.on_changed(update)
altitude_slider.on_changed(update)
camber_slider.on_changed(update)

update(None)

plt.show()
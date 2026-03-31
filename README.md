# Projectile Motion Simulator with Aerodynamic Drag

Interactive projectile simulator comparing ideal trajectories vs real-world drag, built with Python, NumPy and Matplotlib.


## What it does
- Simulates projectile motion with quadratic aerodynamic drag using Euler integration
- Side-by-side comparison of drag vs ideal (no drag) trajectory
- Range vs launch angle plot — shows how drag shifts the optimal angle below 45°
- Three sliders: initial velocity, launch angle, drag coefficient

## The maths
Equations of motion with quadratic drag:
```
ax = -(1/m) · (½ρCdA·v²) · (vx/v)
ay = -g - (1/m) · (½ρCdA·v²) · (vy/v)
```

Numerically integrated using Euler method with dt = 0.001s.

## Run it
```bash
pip install numpy matplotlib
python projectile.py
```

## What I learned
- Applying Newton's second law with resistive forces
- Euler numerical integration from scratch
- How aerodynamic drag reduces range and shifts optimal launch angle
- Directly derived from Engineering Mechanics coursework

## Built with
Python · NumPy · Matplotlib

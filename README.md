# Coulomb N-Body Simulator

A 2D electrostatics simulation in Python. Charged particles attract and repel each other through Coulomb's law, collide, and can be pushed by an external electric field, while the system's center of mass is tracked live.

*Built Oct–Nov 2025 during my first semester of college. Uploaded Nov 2026.*

## What it does

- **Pairwise Coulomb forces.** Every frame, each particle feels the force from every other particle (N-body, O(N²)). Opposite charges attract, like charges repel.
- **Collisions.** When two particles touch, their velocities are split into a normal part (along the line between them) and a tangential part. The normal parts are exchanged using conservation of momentum with a coefficient of restitution *e* (set to 1, so collisions are elastic), and overlapping particles are pushed apart.
- **External electric field.** Press **spacebar** to switch a uniform vertical field on or off. Positive and negative charges get pushed in opposite directions.
- **Center of mass.** The yellow dot is the system's center of mass. Its position and acceleration are shown on screen. With only internal forces, the center-of-mass acceleration should stay near zero, which works as a check on momentum conservation. Turn the field on and watch it change.
- **Time stepping.** Acceleration → velocity → position, updated at 120 steps per second (semi-implicit Euler).

Red = positive charge, blue = negative charge.

## Run it

Requires Python 3. It uses only the standard library (`turtle`, `math`, `random`, `time`).

```bash
python simulator.py
```

Change `num_particles` near the top of the file to simulate more or fewer particles (default 100).

## Parameters

| Name | Meaning | Default |
|---|---|---|
| `num_particles` | number of particles | 100 |
| `k` | Coulomb constant (scaled for screen units) | 9000 |
| `dt` | time step | 1/120 s |
| `e` | coefficient of restitution | 1.0 (elastic) |
| `e_field_strength` | external field strength | 20000 |

## Limitations

- Units are screen units, not SI.
- No walls, so particles can drift off screen.
- The force loop is O(N²) in pure Python, so it slows down with many particles.

## Looking back

This was my first project in stepping a physical state forward in time, which later became the foundation of my error-state Kalman filter work. Today I'd vectorize the force calculation with NumPy, add boundaries, and look harder at the integrator, since the choice of integration scheme matters a lot for long-run energy and momentum behavior.

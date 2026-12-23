---
tags: [lesson, relativity]
---

Special relativity from two rules. Everything else (time dilation, length contraction, $E = mc^2$) is derived from them. This is the physics behind the muons in [[Muon g-2 paper from zero|the g-2 paper]] and the [[Project - CosmicWatch muon detector|CosmicWatch]].

> [!info] The two postulates
> 1. The laws of physics are the same in every inertial frame (no experiment can tell who is "really" moving).
> 2. The speed of light is the same, $c$, in every inertial frame.

## 1. Time dilation from the light clock

![[lesson_relativity-fig1.png]]

A light pulse bounces between two mirrors a distance $L$ apart. In the clock's own frame one tick is

$$
\Delta t_0 = \frac{2L}{c}
$$

Now watch the clock move past at speed $v$. The light travels a slanted path, but still at speed $c$ (postulate 2). Half a tick: the light goes $c\,\Delta t/2$ along the slant while the clock moves $v\,\Delta t/2$. Pythagoras:

$$
\Big(\frac{c\,\Delta t}{2}\Big)^2 = L^2 + \Big(\frac{v\,\Delta t}{2}\Big)^2
\quad\Rightarrow\quad
\Delta t = \frac{2L/c}{\sqrt{1 - v^2/c^2}}
$$

$$
\boxed{\Delta t = \gamma\,\Delta t_0,\qquad \gamma = \frac{1}{\sqrt{1-\beta^2}},\quad \beta = \frac vc}
$$

Moving clocks run slow. $\Delta t_0$ (the **proper time**) is measured by the clock that is present at both events.

## 2. Length contraction

A rod of rest length $L_0$ moving along its length is measured shorter:

$$
L = \frac{L_0}{\gamma}
$$

Only along the motion; sizes across the motion do not change.

## 3. Worked: why cosmic muons reach the ground

Muons are made about $15\,\mathrm{km}$ up, with $v = 0.998c$. Lifetime at rest $\tau = 2.197\,\mu\mathrm s$.

$$
\gamma = \frac{1}{\sqrt{1-0.998^2}} = 15.8
$$

- Without relativity a muon goes about $v\tau = 0.66\,\mathrm{km}$ in one lifetime. Fraction surviving $15\,\mathrm{km}$: $e^{-50.1/2.197} \approx 10^{-10}$. None would arrive.
- With relativity: the trip takes $50.1\,\mu\mathrm s$ in the lab, but only $50.1/15.8 = 3.17\,\mu\mathrm s$ on the muon's own clock. Survival: $e^{-3.17/2.197} = 0.24$. About a quarter arrive, and that is what detectors see.
- In the muon's frame: the atmosphere is contracted to $15/15.8 = 0.95\,\mathrm{km}$. Same answer, different story.

**In the g-2 ring:** $\gamma = 29.3$, so the dilated lifetime is $\gamma\tau = 64.4\,\mu\mathrm s$. In that time a muon travels $19.3\,\mathrm{km}$, about 430 laps of the $44.7\,\mathrm m$ ring.

## 4. The Lorentz transformation

For a frame moving at $v$ along $x$:

$$
x' = \gamma(x - vt),\qquad t' = \gamma\Big(t - \frac{vx}{c^2}\Big)
$$

The $vx/c^2$ term means **simultaneity is relative**: two events at the same time but different places in one frame happen at different times in another.

**Velocity addition** (an object moving at $u'$ in a frame that moves at $v$):

$$
u = \frac{u' + v}{1 + u'v/c^2}
$$

Put $u' = c$: you get $u = c$. Nothing goes faster than light.

## 5. Energy and momentum

$$
\boxed{E = \gamma mc^2,\qquad p = \gamma mv,\qquad E^2 = (pc)^2 + (mc^2)^2,\qquad K = (\gamma-1)mc^2}
$$

At rest $E = mc^2$. For small speeds $K \approx \tfrac12mv^2$ (expand $\gamma \approx 1 + \beta^2/2$). Useful shortcuts: $\beta = pc/E$ and $\gamma = E/mc^2$.

**Worked (g-2 magic momentum):** $p = 3.094\,\mathrm{GeV}/c$, $m_\mu c^2 = 0.10566\,\mathrm{GeV}$:

$$
E = \sqrt{3.094^2 + 0.10566^2}\,\mathrm{GeV} = 3.0958\,\mathrm{GeV},\qquad \gamma = \frac{3.0958}{0.10566} = 29.30
$$

**Photons** ($m = 0$): $E = pc$.

**Magnetic bending with relativity:** a charge in a field $B$ still moves on a circle, with $r = \dfrac{p}{qB} = \dfrac{\gamma mv}{qB}$. Use the relativistic momentum.

> [!warning] Traps
> - Decide which clock is present at both events: that one measures proper time.
> - Use $p = \gamma mv$, never $mv$, when $\gamma$ is not close to 1.
> - $K = \tfrac12mv^2$ is wrong at high speed; use $(\gamma-1)mc^2$.
> - In particle physics units: $mc^2$ in MeV, $p$ in MeV/$c$, $E$ in MeV. Then $E^2 = p^2 + m^2$ with the $c$'s dropped.

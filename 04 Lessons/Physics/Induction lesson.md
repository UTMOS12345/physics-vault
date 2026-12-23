---
tags: [lesson, electrodynamics, induction]
---

The chat lesson on induction, rewritten as a note. The full chapter is [[10 Induction]]; this note answers the questions that came up: where $BLv/R$ comes from, what the braking force is, where the energy goes, and what the point of it all is.

> [!info] The whole topic in one sentence
> A **changing magnetic flux** through a loop pushes charges around the loop (an EMF). The current that flows always **fights the change** that made it (Lenz). Energy conservation forces that sign.

## 1. Flux: how much field goes through the loop

$$
\Phi = B A\cos\theta \qquad [\mathrm{Wb} = \mathrm{T\,m^2}]
$$

$\theta$ is the angle between $\vec B$ and the normal to the loop. Field straight through the loop: $\Phi = BA$. Field lying in the loop's plane: $\Phi = 0$.

Faraday's law:

$$
\boxed{\mathcal E = -\frac{d\Phi}{dt}}
$$

The flux can change in three ways: $B$ changes, the area $A$ changes, or the angle $\theta$ changes. Each one gives an EMF.

## 2. The sliding rod: where $BLv/R$ comes from

![[lesson_induction-fig1.png]]

A rod of length $L$ slides at speed $v$ along two rails. The rails are joined by a resistor $R$, and $\vec B$ points into the page.

**Way 1: flux.** The loop is the rectangle between $R$ and the rod. If the rod is a distance $x$ from $R$, the area is $Lx$:

$$
\Phi = BLx \quad\Rightarrow\quad \mathcal E = \frac{d\Phi}{dt} = BL\frac{dx}{dt} = BLv
$$

**Way 2: force on the charges.** A charge $q$ inside the rod moves with the rod, so it feels the magnetic force $qvB$ *along* the rod. Pushing the charge the length $L$ does work $qvBL$. Work per charge is the EMF:

$$
\mathcal E = \frac{W}{q} = vBL
$$

Both ways give the same answer. Faraday's law is just a short way of writing the Lorentz force here.

**The current.** Ohm's law for the whole loop:

$$
\boxed{I = \frac{\mathcal E}{R} = \frac{BLv}{R}}
$$

**Direction (Lenz).** The rod moves right, so the area and the flux into the page grow. The current must make its own field *out of* the page inside the loop to fight the growth, so it flows counterclockwise: **up** through the rod. Check with the force on a positive charge: $\vec v\times\vec B$ with $\vec v$ to the right and $\vec B$ into the page points up. ✓

## 3. The braking force $B^2L^2v/R$

The rod now carries current $I$ in a magnetic field, so the field pushes on it (chapter 9):

$$
F = BIL = BL\cdot\frac{BLv}{R} = \boxed{\frac{B^2L^2v}{R}}
$$

Direction: $I\vec L\times\vec B$ with $I$ up and $\vec B$ into the page points **left**, against $\vec v$. The force always opposes the motion, and it grows with speed, like air drag. That is why it is called the *braking* (magnetic drag) force. Magnetic brakes on trains and roller coasters work exactly like this.

## 4. Energy: where the work goes (this is "the point")

To keep the rod moving at constant $v$, you must push with $F = B^2L^2v/R$. Your power is

$$
P_{\text{you}} = Fv = \frac{B^2L^2v^2}{R}
$$

The resistor heats up at

$$
P_{\text{heat}} = I^2R = \Big(\frac{BLv}{R}\Big)^2 R = \frac{B^2L^2v^2}{R}
$$

They are equal. Every joule of your mechanical work becomes electrical energy, and then heat in $R$. **This is a generator:** motion in, electricity out. Run it backwards (push a current through the rod) and it is a motor.

> [!warning] Why Lenz's sign is forced
> Suppose the current flowed the other way. Then the force would push the rod *forward*, it would speed up, the current would grow, the push would grow... free energy from nothing. Energy conservation rules that out, so the induced current must always oppose the change.

## 5. Worked numbers

$B = 0.50\,\mathrm{T}$, $L = 0.20\,\mathrm{m}$, $v = 3.0\,\mathrm{m/s}$, $R = 0.10\,\Omega$:

$$
\begin{gathered}
\mathcal E = BLv = 0.30\,\mathrm V,\qquad I = \mathcal E/R = 3.0\,\mathrm A,\qquad F = BIL = 0.30\,\mathrm N \\
P = Fv = 0.90\,\mathrm W = I^2R = 0.90\,\mathrm W\ ✓
\end{gathered}
$$

## 6. The rod left alone (coasting)

Give the rod (mass $m$) a kick to speed $v_0$ and let go. Only the braking force acts:

$$
m\frac{dv}{dt} = -\frac{B^2L^2}{R}v \quad\Rightarrow\quad v(t) = v_0e^{-t/\tau},\qquad \tau = \frac{mR}{B^2L^2}
$$

- Distance until it stops: $x = \int_0^\infty v\,dt = v_0\tau = \dfrac{mRv_0}{B^2L^2}$.
- Total heat: all the kinetic energy, $Q = \tfrac12mv_0^2$.
- Charge that flowed: $q = \Delta\Phi/R = BLx/R = mv_0/(BL)$.

With $m = 50\,\mathrm g$ and the numbers above: $\tau = 0.50\,\mathrm s$, $x = 1.5\,\mathrm m$ for $v_0 = 3\,\mathrm{m/s}$, $q = 1.5\,\mathrm C$.

**Falling rod (vertical rails).** Gravity pulls down, the brake pushes up. Terminal speed when they balance:

$$
mg = \frac{B^2L^2v_t}{R}\quad\Rightarrow\quad v_t = \frac{mgR}{B^2L^2}
$$

(For the numbers above: $v_t \approx 4.9\,\mathrm{m/s}$.)

## 7. The other EMFs

| Situation | EMF | How to get it |
|:--|:--|:--|
| Rod of length $L$ spinning about one end at $\omega$ | $\tfrac12B\omega L^2$ | speed varies along the rod, $\int_0^L B\omega r\,dr$ |
| Coil of $N$ turns, area $A$, spinning at $\omega$ | $NBA\omega\sin\omega t$ | $\Phi = BA\cos\omega t$ |
| Changing $B$ in a solenoid, radius $r$ inside | $E = \dfrac r2\dfrac{dB}{dt}$ (induced electric field) | $E\cdot2\pi r = \pi r^2\,dB/dt$ |
| Self-inductance | $\mathcal E = -L\,dI/dt$ | solenoid: $L = \mu_0N^2A/\ell$, energy $\tfrac12LI^2$ |
| $RL$ circuit | $I = \dfrac{\mathcal E}{R}\big(1-e^{-t/\tau}\big)$, $\tau = L/R$ | the inductor resists changes in current |

> [!warning] Traps
> - Flux changes, not flux itself, give an EMF. A big constant field does nothing.
> - Find the direction with Lenz *before* writing signs.
> - Constant speed needs a constant applied force; the net force is zero.
> - In energy questions, check: work done = heat + change in kinetic energy.

Practice: [[Mock 1 - semi-final]] problem 2 (capacitor rail launcher) uses all of this. Formulas: [[Electricity cheat sheet]].

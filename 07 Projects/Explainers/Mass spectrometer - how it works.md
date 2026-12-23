---
tags: [project, electrodynamics, magnetism]
---

"The thing that measures a particle's mass." A mass spectrometer turns mass into a distance you can measure: heavier ions bend less in a magnetic field. The physics is only [[09 Magnetic forces|the magnetic force on a moving charge]].

![[lesson_projects-fig2.png]]

## The three stages

**1. Make ions and accelerate them.** Knock an electron off each atom (charge $q = +e$) and accelerate through a voltage $V$: $qV = \tfrac12mv^2$. Different masses come out with different speeds.

**2. Velocity selector.** Crossed fields between two plates: the electric field $E$ pushes the ion one way, the magnetic field $B$ pushes it the other way. Only ions with exactly

$$
qE = qvB\quad\Rightarrow\quad \boxed{v = \frac EB}
$$

go straight through the exit slit. Now every ion that continues has the *same* speed.

**3. Bending.** In the second field $B'$ the magnetic force is the centripetal force:

$$
qvB' = \frac{mv^2}{r}\quad\Rightarrow\quad r = \frac{mv}{qB'}\quad\Rightarrow\quad \boxed{m = \frac{qBB'r}{E}}
$$

The ions travel half a circle and land on the detector a distance $2r$ from the entrance. Measure the landing spot, get the mass. Heavier ion → bigger radius → lands farther.

## Worked: the two neon isotopes

Singly charged neon ions, $E = 2.0\times10^4\,\mathrm{V/m}$, $B = B' = 0.10\,\mathrm T$:

$$
v = \frac EB = 2.0\times10^5\,\mathrm{m/s}
$$

| Isotope | mass | $r = mv/(eB')$ | lands at $2r$ |
|:--|:--|:--|:--|
| $^{20}$Ne | $20\,\mathrm u = 3.32\times10^{-26}\,\mathrm{kg}$ | $0.415\,\mathrm m$ | $0.829\,\mathrm m$ |
| $^{22}$Ne | $22\,\mathrm u = 3.65\times10^{-26}\,\mathrm{kg}$ | $0.456\,\mathrm m$ | $0.912\,\mathrm m$ |

The two spots are $8.3\,\mathrm{cm}$ apart: easy to separate. This is how isotopes were discovered (J. J. Thomson and Aston found that neon comes in two masses).

## Where it is used

- Measuring isotope ratios: carbon dating, the age of rocks, where food comes from.
- Identifying unknown molecules in chemistry and medicine.
- In particle physics the same idea measures **momentum**: a tracker in a magnet measures the radius $r$ of a track, and $p = qBr$. The g-2 storage ring is the same equation run backwards: they choose $p$ and $B$, and that fixes $R_0 = p/(eB) = 7.112\,\mathrm m$.

> [!question] Try it
> 1. Show that if the ions skip the velocity selector and come straight from an accelerating voltage $V$, then $r = \dfrac1{B'}\sqrt{\dfrac{2mV}{q}}$, so $r \propto \sqrt m$.
> 2. With the same fields, chlorine-35 and chlorine-37 ions go through. How far apart are their spots? Why is it the same answer as for neon? (Answer: $8.3\,\mathrm{cm}$ again, because $r \propto m$ and both pairs differ by $2\,\mathrm u$.)

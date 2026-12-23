---
tags: [cheatsheet, mechanics, gravitation]
---


> **One page. Three laws, five problem types, three traps.**
> Everything you need to score on Kepler problems. The *why* is optional; the *how* is not.

---

## The picture

A planet goes around the Sun on a slightly squashed circle, an **ellipse**.
The Sun is **not** in the middle: it sits a little to one side.

```
            .-~~~~~~~~~~~~~~~~-.
         .'                      '.
        /                          \
       ●──────────────────☉─────────●
    aphelion          Sun    perihelion
        \                          /
         '.                      .'
            '-~~~~~~~~~~~~~~~~-'

       |<───── r_a ──────>|<─ r_p ─>|
```

| Name | Symbol | Meaning |
|---|---|---|
| perihelion | $r_p$ | closest distance to the Sun |
| aphelion | $r_a$ | farthest distance from the Sun |
| semi-major axis | $a$ | the orbit's "average radius" |
| eccentricity | $e$ | how squashed: $0$ = circle, close to $1$ = very long |

$$
a = \frac{r_p + r_a}{2}
\qquad\qquad
e = \frac{r_a - r_p}{r_a + r_p}
$$

---

## Law 1 — The shape

> Orbits are ellipses, with the Sun at one focus.

For problems you only need one thing from it: **the average radius $a$**.
For a circle, $a$ is simply the radius.

---

## Law 2 — The speed

> Close to the Sun → **fast**. Far from the Sun → **slow**.

$$
\boxed{\,v_p\, r_p = v_a\, r_a\,}
$$

**Why:** gravity pulls straight at the Sun, so it cannot change the planet's "amount of turning" $m\,v\,r$.
It is the figure-skater effect: arms in (small $r$) → faster spin.

> Use it **only at the two ends** (perihelion and aphelion), where the velocity is perpendicular to the radius.

---

## Law 3 — The time

> A bigger orbit means a much longer year.

$$
\boxed{\,T^2 \propto a^3\,}
$$

Almost always used as a **ratio**, for two bodies orbiting the **same** centre:

$$
\boxed{\,\frac{T_2}{T_1} = \left(\frac{a_2}{a_1}\right)^{3/2}\,}
$$

| Situation | Formula |
|---|---|
| Around the Sun, in years and AU | $T = a^{3/2}$ |
| Around anything, with masses | $T^2 = \dfrac{4\pi^2 a^3}{GM}$ |
| Around the Earth, using the lowest orbit | $T = 84\ \text{min}\cdot\left(\dfrac{r}{R_E}\right)^{3/2}$ |

**Where it comes from** (circle, two lines). Gravity is the centripetal force:

$$
\frac{GMm}{r^2} = \frac{mv^2}{r}
\;\;\Rightarrow\;\;
v = \sqrt{\frac{GM}{r}}
$$

$$
T = \frac{2\pi r}{v} = 2\pi\sqrt{\frac{r^3}{GM}}
\;\;\Rightarrow\;\;
T^2 = \frac{4\pi^2}{GM}\,r^3
$$

---

## How olympiad problems use it

| The problem gives you… | Do this | Example |
|---|---|---|
| a distance, asks for the period (or the reverse) | ratio form of Law 3 | Neptune at $30$ AU: $T = 30^{3/2} \approx 164$ years |
| the speed at one end, asks for the other end | $v_p r_p = v_a r_a$ | $40$ km/s at $1$ AU → at $5$ AU: $40/5 = 8$ km/s |
| an ellipse ($r_p$, $r_a$), asks for the period | find $a$ first, then Law 3 | $r_p = 1$, $r_a = 7$ AU → $a = 4$ → $T = 4^{3/2} = 8$ years |
| a moon's orbit, asks for the planet's mass | $M = \dfrac{4\pi^2 r^3}{G T^2}$ | the Moon's orbit → $M_E \approx 6\cdot10^{24}$ kg |
| satellite heights around the Earth | $T = 84\ \text{min}\cdot(r/R)^{3/2}$ | at $r = 4R$: $84 \cdot 8$ min $\approx 11$ h |

---

## The three traps

1. **Use $a$, never $r_p$ or $r_a$ alone**, in Law 3.
2. **Same centre only.** Earth's satellites and the Sun's planets have different constants $4\pi^2/(GM)$.
3. **Measure $r$ from the centre.** For a satellite: $r = R + h$, not $h$.

---

## Bonus — only for harder problems

Total energy depends only on $a$:

$$
E = -\frac{GMm}{2a}
$$

Speed anywhere on the orbit (the *vis-viva* equation):

$$
v^2 = GM\left(\frac{2}{r} - \frac{1}{a}\right)
$$

Check: on a circle ($r = a$) it gives $v^2 = GM/a$; for escape ($a \to \infty$) it gives $v^2 = 2GM/r$.

---

## Quick self-test

1. Mars is $1.52$ AU from the Sun. How long is its year?
2. A comet comes as close as $r_p = 2$ AU to the Sun (perihelion) and goes as far as $r_a = 8$ AU (aphelion). What is its period?
3. In that comet orbit, how many times faster is it at $2$ AU than at $8$ AU?

<details>
<summary><b>Answers</b></summary>

1. $T = 1.52^{3/2} \approx 1.87$ years
2. $a = \dfrac{2 + 8}{2} = 5$ AU, so $T = 5^{3/2} \approx 11.2$ years
3. $\dfrac{v_p}{v_a} = \dfrac{r_a}{r_p} = \dfrac{8}{2} = 4$ times faster

</details>

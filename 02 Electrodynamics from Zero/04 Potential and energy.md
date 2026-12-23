---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Fields are arrows, and adding arrows is slow. Potential is a single number at each point: the energy per coulomb, like height in a landscape. Positive charges roll downhill, negative charges roll uphill. For any question about *speeds* or *distances* (not times), energy conservation with potential skips the whole path.
>

## From work to potential

Move a charge $q$ from point $A$ to point $B$ in the field of a fixed charge $Q$. The work done by the field is $\int F\,dr$. Coulomb's force changes with distance, so we integrate ("add tiny steps"): 
$$
W_{A\to B}=\int_{r_A}^{r_B}\frac{kQq}{r^2}\,dr=kQq\left(\frac1{r_A}-\frac1{r_B}\right).
$$
 The answer depends only on the two end points, never on the path. So we can give every point a number, the **potential**, and write work as a difference: 
$$
\varphi=\frac{kQ}{r}\ [\mathrm V],\qquad W_{A\to B}=q\,(\varphi_A-\varphi_B),\qquad U=q\varphi=\frac{kQq}{r}.
$$

-   **Potentials are plain numbers**: for many charges, add $kq_i/r_i$ with signs. Much faster than adding field arrows.

-   **Field from potential:** $E=-\dfrac{d\varphi}{dx}$. $\vec E$ points downhill, along the steepest drop, perpendicular to the equipotential surfaces. In a uniform field $U=Ed$.

-   **The electron-volt:** $1\,\mathrm{eV}=1.6\cdot10^{-19}\,\mathrm{J}$, the energy an electron gains across $1\,\mathrm{V}$. Useful shortcut for nuclei: $ke^2=1.44\,\mathrm{MeV\cdot fm}$.

## The tool: energy conservation

$$
K_A+q\varphi_A=K_B+q\varphi_B,\qquad\text{energy of a set of charges: }U=\sum_{\text{pairs}}\frac{kq_iq_j}{r_{ij}}\ \text{(each pair once)}.
$$
 If both bodies can move, add momentum conservation. "Closest approach" or "maximum compression" always means *equal velocities* at that moment.

> [!example] Worked problem 4.1: accelerating an electron
>
> *An electron starts from rest and is accelerated through $U=1\,\mathrm{kV}$. Find its speed.*
>
> **Chain.** The field does work $eU$, all of it becoming kinetic energy: $eU=\tfrac12mv^2$.
>
> **Solve.** $v=\sqrt{\dfrac{2eU}{m}}=\sqrt{\dfrac{2\cdot1.6\cdot10^{-19}\cdot10^3}{9.11\cdot10^{-31}}}=\boxed{1.9\cdot 10^{7}\,\mathrm{m/s}}$.
>
> **Check.** That is $6\%$ of $c$; the energy $1\,\mathrm{keV}$ is tiny next to $m_ec^2=511\,\mathrm{keV}$, so the classical formula is fine (Chapter 13 shows when it is not).
>

> [!example] Worked problem 4.2: closest approach (Rutherford)
>
> *An alpha particle (charge $2e$) with $K=5\,\mathrm{MeV}$ heads straight at a gold nucleus (charge $79e$). How close does it get?*
>
> **Picture.** The alpha comes in, slows down, stops at $r_{\min}$ and turns back. The nucleus is about 50 times heavier and barely moves.
>
> **Chain.** At $r_{\min}$ the speed is zero, so all kinetic energy has become potential energy: $K=\dfrac{k(2e)(79e)}{r_{\min}}$.
>
> **Solve.** With $ke^2=1.44\,\mathrm{MeV\cdot fm}$: 
> $$
> r_{\min}=\frac{158\cdot1.44\,\mathrm{MeV\,fm}}{5\,\mathrm{MeV}}=\boxed{46\,\mathrm{fm}=4.6\cdot 10^{-14}\,\mathrm{m}}.
> $$
>
>
> **Meaning.** The nucleus must be smaller than this. That is how Rutherford found that the nucleus is tiny.
>

> [!example] Worked problem 4.3: two charged balls let go
>
> *Two small balls carrying $1\,\mathrm{\mu C}$ each are held $10\,\mathrm{cm}$ apart and released. Find their final speeds if (a) both have mass $m=1\,\mathrm{g}$, (b) one has $m$ and the other $2m$.*
>
> **Physics.** They repel and fly apart. Far away all the initial potential energy $kq^2/d=0.09\,\mathrm{J}$ is kinetic energy. Total momentum stays zero.
>
> **(a).** Equal masses, so equal speeds: $\dfrac{kq^2}{d}=2\cdot\tfrac12mv^2$, so $v=q\sqrt{\dfrac{k}{md}}=\boxed{9.5\,\mathrm{m/s}}$ each.
>
> **(b).** Momentum: $mv_1=2mv_2$, so $v_1=2v_2$. Energy: $\tfrac12m(2v_2)^2+\tfrac12(2m)v_2^2=3mv_2^2=0.09\,\mathrm{J}$, so $v_2=\boxed{5.5\,\mathrm{m/s}}$, $v_1=\boxed{11\,\mathrm{m/s}}$.
>
> **Check.** The lighter ball gets the larger share of the energy (two thirds). Same as in any explosion.
>

> [!example] Worked problem 4.4: spheres joined by a wire
>
> *Two metal spheres, radii $1\,\mathrm{cm}$ and $2\,\mathrm{cm}$, far apart, are joined by a thin wire and share $30\,\mathrm{nC}$. Find each charge and the common potential.*
>
> **Physics.** A wire lets charge flow until the potentials are equal (no field along the wire).
>
> **Solve.** $\dfrac{kq_1}{R_1}=\dfrac{kq_2}{R_2}$, so $q\propto R$: $q_1=\boxed{10\,\mathrm{nC}}$, $q_2=\boxed{20\,\mathrm{nC}}$, and $\varphi=\dfrac{kq_1}{R_1}=\boxed{9\,\mathrm{kV}}$.
>
> **Insight.** Surface density $\sigma=q/(4\pi R^2)\propto1/R$: the *smaller* sphere has the stronger surface field. That is why charge leaks from sharp points and why lightning rods are pointed.
>

> [!example] Worked problem 4.5: energy of an arrangement
>
> *How much work is needed to bring three charges $q$ from far away to the corners of an equilateral triangle of side $a$? If the triangle then grows to side $2a$, how much work does the field do?*
>
> **Solve.** Three pairs, each $kq^2/a$: $\boxed{W=3kq^2/a}$. At side $2a$ the energy is $3kq^2/(2a)$; the field does work equal to the energy released, $\boxed{3kq^2/(2a)}$ (2025 Uzbek test, question 26).
>

> [!warning] Traps
>
> -   An electron gains energy moving toward *higher* potential.
>
> -   $\varphi=0$ does not mean $E=0$ (midway between $+q$ and $-q$), and $E=0$ does not mean $\varphi=0$ (midway between $+q$ and $+q$).
>
> -   Pair energy is $kq_1q_2/r$, with signs, not over $r^2$, and each pair is counted once.
>

> [!question] Practice (solutions at the end)
>
> 1.  Charges $+q,-q,+q,-q$ sit at the corners of a square of side $a$, in that order round the square. Find $\varphi$ and $E$ at the centre.
>
> 2.  A proton with $1\,\mathrm{MeV}$ is fired straight at a fixed proton. How close does it get? Is that within the range of nuclear forces (about $2\,\mathrm{fm}$)?
>


---
[[03 Gauss's law|← 03 Gauss's law]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[05 Conductors and image charges|05 Conductors and image charges →]]

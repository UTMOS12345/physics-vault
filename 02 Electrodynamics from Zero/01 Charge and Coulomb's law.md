---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Everything in this course starts from one fact: charges push or pull each other. Like charges repel, opposite charges attract, and the force falls off as $1/r^2$. Every later chapter is this law organised more cleverly.
>

## What charge is

-   **Two kinds**, $+$ and $-$. A body is charged when it has more or fewer electrons than protons.

-   **Quantised:** every charge is a whole number times $e=1.6\cdot10^{-19}\,\mathrm{C}$. One coulomb is $1/e=6.25\cdot10^{18}$ electrons (this number appeared in the 2025 IPhyC semi-final).

-   **Conserved:** charge moves from body to body but never appears or disappears. Two identical metal balls that touch end up with *half the total each*. If the charges had opposite signs, they first cancel, then the rest is shared.

-   **Conductors** (metals) have free electrons that move through the whole body; **insulators** (glass, plastic) don't. That difference decides everything in Chapter 5.

## Coulomb's law

$$
F=k\,\frac{|q_1q_2|}{r^2},\qquad k=\frac{1}{4\pi\varepsilon_0}=9\cdot10^9\,\mathrm{N\,m^2/C^2},\qquad\text{in a dielectric: }F=\frac{k\,q_1q_2}{\varepsilon\,r^2}.
$$

-   The force acts along the line joining the charges, and **both charges feel the same size of force** (Newton's third law), even if one charge is a thousand times bigger.

-   **Why $1/r^2$?** The influence of a point charge spreads evenly over spheres of area $4\pi r^2$. Double the distance, four times the area, a quarter of the force. Chapter 3 turns this picture into Gauss's law.

-   **How strong?** For an electron and a proton the electric force is about $10^{39}$ times their gravity. Gravity never matters for single particles; it only wins for huge neutral bodies.

> [!tip] What to draw
>
> 1.  Each charge as a dot with its sign; the distances between them as dashed lines.
>
> 2.  On the charge you care about: **one arrow per other charge**, away from like charges, toward opposite charges.
>
> 3.  Add the arrows as vectors. First look for arrows that cancel by symmetry; only then compute components.
>
> The formula gives only the *size* of each arrow. The direction comes from your drawing.
>

> [!example] Worked problem 1.1: a third charge between $Q$ and $9Q$
>
> *Positive charges $Q$ and $9Q$ are fixed $d=100\,\mathrm{cm}$ apart. Where on the line between them does a third charge stay in equilibrium?* (From an Uzbek regional test.)
>
> ![[ed01-fig1.png]]
>
> **Physics.** The third charge is pushed (or pulled) by both fixed charges. Between two like charges the two forces point in opposite directions, so a balance point exists there.
>
> **Chain.** Equilibrium means equal sizes: $\dfrac{kQq}{x^2}=\dfrac{k\,9Qq}{(d-x)^2}$.
>
> **Solve.** The $q$ cancels, so **the sign and size of the third charge don't matter** for its position. Taking square roots: 
> $$
> \frac{d-x}{x}=3\quad\Rightarrow\quad x=\frac d4=\boxed{25\,\mathrm{cm}\text{ from }Q}.
> $$
>  In general $x=\dfrac{d}{1+\sqrt{Q_2/Q_1}}$ from $Q_1$.
>
> **Check.** The point is nearer the *smaller* charge: the weaker charge must be closer to push equally hard. Sensible.
>
> **Follow-ups examiners like:**
>
> -   *Opposite signs* ($Q$ and $-9Q$): between them both forces point the same way, so there is no balance there. The point is outside, beyond the smaller charge: $\dfrac{x}{x+d}=\dfrac13$, so $x=d/2$ beyond $Q$.
>
> -   *Is it stable?* Push a positive $q$ slightly sideways: both charges push it further out, so the equilibrium is unstable. No arrangement of fixed charges can hold a charge in stable equilibrium (Earnshaw's theorem). One sentence like this earns bonus credit.
>

> [!example] Worked problem 1.2: two hanging charged balls
>
> *Two identical balls of mass $m=1\,\mathrm{g}$ hang from one point on threads of length $l=50\,\mathrm{cm}$. With equal charges $q$, each thread makes $\alpha=10^\circ$ with the vertical. Find $q$.*
>
> ![[ed01-fig2.png]]
>
> **Physics.** Each ball is in equilibrium under three forces: weight $mg$ (down), the electric push $F$ (sideways, away from the other ball) and the tension $T$ (along the thread). Three forces in balance close into a triangle when drawn nose to tail.
>
> **Chain.** Triangle $\Rightarrow$ $F=mg\tan\alpha$; Coulomb $\Rightarrow$ $F=kq^2/r^2$; geometry $\Rightarrow$ $r=2l\sin\alpha$.
>
> **Solve.** 
> $$
> r=2\cdot0.5\cdot\sin10^\circ=0.174\,\mathrm{m},\qquad F=10^{-3}\cdot9.81\cdot\tan10^\circ=1.73\cdot10^{-3}\,\mathrm{N},
> $$
>
> $$
> q=r\sqrt{\frac Fk}=0.174\sqrt{\frac{1.73\cdot10^{-3}}{9\cdot10^{9}}}=\boxed{7.6\cdot 10^{-8}\,\mathrm{C}\approx 76\,\mathrm{nC}}.
> $$
>
>
> **Check.** Charges from rubbing are typically tens of nanocoulombs, so this is realistic. **Trap:** $r$ is the distance *between the balls*, $2l\sin\alpha$, not $l\sin\alpha$.
>
> **Variation:** the balls are lowered into oil (permittivity $\varepsilon$, density $\rho_0$) and the angle stays the same. Find the density $\rho$ of the balls. In oil Coulomb's force shrinks by $\varepsilon$, and buoyancy reduces the effective weight by the factor $(1-\rho_0/\rho)$. The angle is unchanged only if both shrink by the same factor: 
> $$
> \varepsilon=\frac{1}{1-\rho_0/\rho}\quad\Rightarrow\quad \rho=\frac{\varepsilon\,\rho_0}{\varepsilon-1}.
> $$
>
>

> [!example] Worked problem 1.3: four charges on a square
>
> *Equal charges $q$ sit at the corners of a square of side $a$. Find the net force on one of them, and the charge $Q$ at the centre that keeps all four in equilibrium.*
>
> **Picture.** At one corner draw three arrows: two from the neighbours (distance $a$, along the sides) and one from the opposite corner (distance $a\sqrt2$, along the diagonal). All point away.
>
> **Solve.** The two neighbour forces, $kq^2/a^2$ each, are perpendicular; their sum is $\sqrt2\,kq^2/a^2$ *along the diagonal*. The far corner adds $kq^2/(2a^2)$ along the same diagonal. Same direction, so they simply add: 
> $$
> F=\left(\sqrt2+\tfrac12\right)\frac{kq^2}{a^2}=\boxed{1.91\,\frac{kq^2}{a^2}}\quad\text{outward along the diagonal.}
> $$
>
>
> **Centre charge.** $Q$ is $a/\sqrt2$ from each corner and must pull inward with the same force: $\dfrac{kqQ}{a^2/2}=1.91\dfrac{kq^2}{a^2}$, so $\boxed{Q=-0.96\,q}$ (negative, to attract).
>
> **Check.** Is the centre charge itself in equilibrium? By symmetry the four pulls on it cancel. Yes.
>

> [!warning] Traps
>
> -   Distances are measured between the charges, never to a pivot or a midpoint.
>
> -   Coulomb's formula is a size. Draw directions first, then add as vectors.
>
> -   Contact between identical conductors: total charge is shared equally (opposite charges cancel first).
>
> -   In a dielectric the force is $\varepsilon$ times weaker.
>

> [!question] Practice (solutions at the end)
>
> 1.  Two identical small metal balls carry $+6\,\mathrm{nC}$ and $-2\,\mathrm{nC}$ at $3\,\mathrm{cm}$. They touch and are put back at the same distance. Find the force before and after, and say whether each attracts or repels.
>
> 2.  Charges $+q$ and $+4q$ are a distance $d$ apart. Where does a third charge stay in equilibrium? What must its charge be for all three charges to be in equilibrium?
>


---
[[00 Course map|← 00 Course map]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[02 Electric field|02 Electric field →]]

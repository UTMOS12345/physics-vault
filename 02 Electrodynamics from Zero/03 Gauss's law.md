---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Chapter 2 added up pieces one by one. When the charge has symmetry (a sphere, a line, a plane) there is a shortcut: count the field lines leaving a closed surface. That count depends only on the charge inside. One line of algebra replaces an integral.
>

## The law

The **flux** through a surface counts the field lines crossing it: $\Phi_E=\int\vec E\cdot d\vec S$ (field times area, using only the part of $E$ perpendicular to the surface). For a *closed* surface: 
$$
\oint\vec E\cdot d\vec S=\frac{Q_{\rm inside}}{\varepsilon_0}.
$$
 **Why it's true.** Each charge sends out a fixed number of field lines, proportional to its charge. Lines from charges inside must all cross the surface on their way out. Lines from charges outside go in on one side and come out on the other, so they add nothing. The $1/r^2$ of Coulomb's law is exactly what makes the count independent of the surface's size.

The law is always true, but only **useful** when symmetry makes $E$ the same size everywhere on the surface and perpendicular to it. Then the integral is just $E$ times the area: 
$$
E\cdot S_{\rm surface}=\frac{Q_{\rm inside}}{\varepsilon_0}.
$$

> [!tip] What to draw
>
> Draw a closed surface **through the point where you want $E$**, with the same symmetry as the charge:
>
> ![[ed03-fig1.png]]
>
> Then: (1) the charge *inside that surface only*; (2) divide by $\varepsilon_0$ and by the area.
>

| The charge is                  | Surface                            | $E\times$ area   | Result                                                |
|:-------------------------------|:-----------------------------------|:-----------------|:------------------------------------------------------|
| point, sphere or shell         | sphere of radius $r$               | $E\cdot4\pi r^2$ | $E=kQ_{\rm in}/r^2$                                   |
| long wire ($\lambda$ per m)    | cylinder, radius $r$, length $L$   | $E\cdot2\pi rL$  | $E=\lambda_{\rm in}/(2\pi\varepsilon_0r)=2k\lambda/r$ |
| big sheet ($\sigma$ per m$^2$) | pillbox, faces of area $S$         | $E\cdot2S$       | $E=\sigma/(2\varepsilon_0)$                           |
| surface of a conductor         | pillbox, one face inside the metal | $E\cdot S$       | $E=\sigma/\varepsilon_0$                              |

These agree with Chapter 2 (line and plane), with no integrals at all.

## The uniformly charged ball

Charge $Q$ spread evenly through a ball of radius $R$.

-   **Outside** ($r>R$): the sphere encloses all of $Q$, so $E=kQ/r^2$, exactly as if all the charge sat at the centre.

-   **Inside** ($r<R$): the sphere encloses only the fraction $(r/R)^3$ of the charge (volume grows as $r^3$):

$$
E\cdot4\pi r^2=\frac{Q}{\varepsilon_0}\frac{r^3}{R^3}\quad\Rightarrow\quad E_{\rm inside}=\frac{kQr}{R^3}.
$$
 $E$ rises linearly from zero at the centre to its largest value $kQ/R^2$ at the surface, then falls as $1/r^2$.

## Conductors

-   Inside the metal $E=0$ in equilibrium; otherwise the free electrons would still be moving.

-   So all extra charge sits on the **surface**, and the whole conductor is at one potential.

-   Just outside the surface $E=\sigma/\varepsilon_0$, perpendicular to it.

-   A charge $Q$ inside a hollow neutral metal shell induces $-Q$ on the inner wall and $+Q$ on the outer wall. Outside, the field is $kQ/r^2$ centred on the *shell's* centre wherever the inner charge sits, because the outer charge spreads evenly.

-   **Shielding:** inside a closed metal box with no charge in it, $E=0$ whatever happens outside (a Faraday cage).

> [!example] Worked problem 3.1: a thick charged shell
>
> *Charge $Q$ is spread evenly through a thick shell with inner radius $a$ and outer radius $b$. Find $E$ everywhere.*
>
> **Picture.** Three regions; in each, a dashed sphere of radius $r$ through the point.
>
> **$r<a$.** The sphere contains no charge: $\boxed{E=0}$.
>
> **$a<r<b$.** It contains the charge between $a$ and $r$, the fraction $\dfrac{r^3-a^3}{b^3-a^3}$ of $Q$: 
> $$
> E=\frac{kQ}{r^2}\cdot\frac{r^3-a^3}{b^3-a^3}.
> $$
>
>
> **$r>b$.** All the charge: $\boxed{E=kQ/r^2}$.
>
> **Check.** $a\to0$ gives the solid ball's $kQr/R^3$; at $r=a$ and $r=b$ the neighbouring formulas agree, as they must where there is no surface charge.
>

> [!example] Worked problem 3.2: a coaxial cable
>
> *A long thin wire carries $\lambda=1\,\mathrm{nC/m}$, inside a coaxial metal tube carrying $-1\,\mathrm{nC/m}$. Find $E$ at $1\,\mathrm{cm}$ from the axis (between them) and outside the tube.*
>
> **Between.** A cylinder of radius $1\,\mathrm{cm}$ encloses only the wire's charge: 
> $$
> E=\frac{\lambda}{2\pi\varepsilon_0r}=\frac{10^{-9}}{2\pi\cdot8.85\cdot10^{-12}\cdot0.01}=\boxed{1.8\,\mathrm{kV/m}},\ \text{pointing outward}.
> $$
>
>
> **Outside.** The enclosed charge is $\lambda-\lambda=0$: $\boxed{E=0}$. That is why coaxial cables do not leak their signal.
>

> [!example] Worked problem 3.3: a spherical hole in a charged ball
>
> *A ball of uniform charge density $\rho$ has a spherical hole whose centre is a distance $d$ from the ball's centre. Find $\vec E$ inside the hole.*
>
> **Idea (superposition).** A hole is the sum of a full ball with density $+\rho$ and a small ball, filling the hole, with density $-\rho$.
>
> **Solve.** Inside a uniform ball, $E=kQr/R^3=\dfrac{\rho r}{3\varepsilon_0}$, pointing radially: $\vec E=\dfrac{\rho\vec r}{3\varepsilon_0}$. Let $\vec r_1$ point from the big centre to the point and $\vec r_2$ from the hole's centre to the point. Then 
> $$
> \vec E=\frac{\rho\vec r_1}{3\varepsilon_0}-\frac{\rho\vec r_2}{3\varepsilon_0}=\frac{\rho(\vec r_1-\vec r_2)}{3\varepsilon_0}=\boxed{\frac{\rho\,\vec d}{3\varepsilon_0}},
> $$
>  since $\vec r_1-\vec r_2=\vec d$ for every point.
>
> **Meaning.** The field in the hole is **uniform**, pointing from the ball's centre toward the hole's centre. A surprise that only superposition reveals.
>

> [!example] Worked problem 3.4: an electron through a charged ball
>
> *A thin tunnel runs along a diameter of a ball with total charge $+Q$ and radius $R$. An electron is released from rest at the surface. Describe its motion and find the period.*
>
> **Physics.** Inside, $E=kQr/R^3$ points outward, so the electron feels $F=-\dfrac{ekQ}{R^3}r$, toward the centre and proportional to $r$: a spring again.
>
> **Solve.** $\omega=\sqrt{\dfrac{ekQ}{mR^3}}$, so $\boxed{T=2\pi\sqrt{\dfrac{4\pi\varepsilon_0mR^3}{eQ}}}$, the same for every amplitude.
>
> **Connection.** It is the same mathematics as a tunnel through the Earth (gravity inside a uniform ball is also $\propto r$). An electron orbiting just inside the ball has the same period.
>

> [!warning] Traps
>
> -   Only the charge *inside* the surface counts, but the field on the surface comes from all charges. Gauss gives $E$ only when symmetry makes the outside charges' effect cancel.
>
> -   Between capacitor plates $E=\sigma/\varepsilon_0$; a single sheet gives $\sigma/(2\varepsilon_0)$.
>
> -   A uniformly charged ball has $E=0$ at the centre, not infinity, and $E\propto r$ inside.
>

> [!question] Practice (solutions at the end)
>
> 1.  A very large slab of thickness $2d$ has uniform charge density $\rho$. Find $E$ inside, at distance $x$ from its middle plane, and outside.
>
> 2.  Two concentric thin shells have radii $R_1<R_2$ and charges $Q_1$ and $Q_2$. Find $E$ in all three regions. What $Q_2$ makes the field outside vanish?
>


---
[[02 Electric field|← 02 Electric field]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[04 Potential and energy|04 Potential and energy →]]

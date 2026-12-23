---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Chapter 8 made magnetic fields; now they push. A magnetic field pushes only on *moving* charges, always sideways to their motion. So it never changes a charge's speed, only its direction: charges in a uniform field move in circles. This chapter holds most of the "advanced problem" material for the semi-final.
>

## The Lorentz force

$$
\vec F=q\left(\vec E+\vec v\times\vec B\right),\qquad |F_B|=qvB\sin\alpha.
$$

-   **Direction** for a positive charge: right-hand rule for $\vec v\times\vec B$ (fingers along $v$, curl them toward $B$, thumb gives $F$), or the school left-hand rule ($B$ into the palm, fingers along $v$, thumb gives $F$). **Reverse it for an electron.**

-   **The magnetic force does no work.** It is always perpendicular to $v$, so the speed and kinetic energy never change in $B$ alone. Only $E$ changes a charge's energy.

## Circles and helices

> [!tip] What to draw
>
> Draw $B$ ($\otimes$), the charge, $v$, then $F$ from $v\times B$. **$F$ points at the centre**, so the centre lies along $F$ at distance $r$. You know which way the charge turns before computing anything.
>
> ![[ed09-fig1.png]]
>
> A positive charge circles counterclockwise here; an electron with the same velocity feels $F$ downward and circles clockwise.
>

$qvB$ supplies the centripetal force $mv^2/r$: 
$$
r=\frac{mv}{qB}=\frac{p}{qB},\qquad T=\frac{2\pi m}{qB},\qquad \omega=\frac{qB}{m}.
$$
 The period **does not depend on the speed**: faster charges run bigger circles in the same time. If $v$ has a part along $B$, that part is unaffected: the path is a **helix** with radius from $v_\perp$ and pitch $h=v_\parallel T$.

> [!example] Worked problem 9.1: the real 2025 IPhyC semi-final problem B2 (6 points)
>
> *A long straight wire carries a current made of $N=6.25\cdot10^{18}$ electrons per second. An electron $2.0\,\mathrm{cm}$ from the wire moves at $1.0\cdot10^5\,\mathrm{m/s}$ perpendicular to the wire's magnetic field. Find the radius of its circular motion.*
>
> **Picture.** The wire, $B$ circling it, the electron with $v\perp B$.
>
> **Physics.** $v\perp B$, so the force is $evB$, perpendicular to $v$: the electron turns, keeping its speed.
>
> **Chain.** electrons per second $\to$ current $\to$ $B$ at $r$ $\to$ force $\to$ radius.
>
> **Solve.** 
> $$
> I=Ne=6.25\cdot10^{18}\cdot1.6\cdot10^{-19}=1.0\,\mathrm{A},\qquad B=\frac{\mu_0I}{2\pi r}=\frac{2\cdot10^{-7}\cdot1}{0.02}=1.0\cdot10^{-5}\,\mathrm{T},
> $$
>
> $$
> evB=\frac{mv^2}{R}\ \Rightarrow\ R=\frac{mv}{eB}=\frac{9.11\cdot10^{-31}\cdot10^5}{1.6\cdot10^{-19}\cdot10^{-5}}=\boxed{5.7\,\mathrm{cm}}.
> $$
>
>
> **Reality check (extra credit).** $R=5.7\,\mathrm{cm}$ is larger than the $2\,\mathrm{cm}$ distance to the wire, and $B$ changes as the electron moves ($B\propto1/r$). The electron cannot actually go round that circle; $R$ is the *radius of curvature at that instant*. Writing this sentence shows the examiner you understand what the number means.
>

> [!example] Worked problem 9.2: an electron in a field, which way and how big
>
> *An electron, accelerated from rest through $100\,\mathrm{V}$, enters $B=1\,\mathrm{mT}$ (into the page) moving to the right. Find the radius, the period and the turning direction.*
>
> **Speed.** $eU=\tfrac12mv^2$, so $v=\sqrt{2eU/m}=5.9\cdot10^6\,\mathrm{m/s}$.
>
> **Radius and period.** $r=\dfrac{mv}{eB}=\boxed{3.4\,\mathrm{cm}}$, $T=\dfrac{2\pi m}{eB}=\boxed{36\,\mathrm{ns}}$.
>
> **Direction.** For a positive charge the force would point up (figure above); the electron feels it *down*, so its centre is below it: it turns **clockwise**.
>
> **Check.** $100\,\mathrm{eV}\ll511\,\mathrm{keV}$: no relativity needed.
>

> [!example] Worked problem 9.3: will it get through the field? (boundary case)
>
> *The electron is accelerated through $U$ and enters, perpendicularly, a strip $d=2\,\mathrm{cm}$ wide filled with $B=5\,\mathrm{mT}$. What is the smallest $U$ that lets it cross?*
>
> **Physics.** Inside the strip it moves on a circle. If the radius is smaller than the width, it turns round and comes back out. "Smallest" means the **boundary case**: the radius equals the width.
>
> **Solve.** $r=\dfrac{mv}{eB}=\dfrac1B\sqrt{\dfrac{2mU}{e}}\ge d$, so 
> $$
> U_{\min}=\frac{eB^2d^2}{2m}=\frac{1.6\cdot10^{-19}\cdot(5\cdot10^{-3})^2\cdot(0.02)^2}{2\cdot9.11\cdot10^{-31}}=\boxed{880\,\mathrm{V}}.
> $$
>
>
> **Lesson.** "Minimum", "maximum", "just barely": find the boundary case and set it equal. Below $U_{\min}$ the electron leaves on the side it entered, after a half circle, shifted by $2r$.
>

> [!example] Worked problem 9.4: a helix
>
> *An electron at $2\cdot10^6\,\mathrm{m/s}$ enters $B=0.01\,\mathrm{T}$ at $30^\circ$ to the field lines. Find the radius and the pitch.* 
> $$
> r=\frac{m\,v\sin30^\circ}{eB}=\boxed{0.57\,\mathrm{mm}},\qquad T=\frac{2\pi m}{eB}=3.6\,\mathrm{ns},\qquad h=v\cos30^\circ\cdot T=\boxed{6.2\,\mathrm{mm}}.
> $$
>  Only $v_\perp$ makes the circle; $v_\parallel$ carries the circle along the field.
>

## Devices

| Device            | Idea                                                                               | Result                                                   |
|:------------------|:-----------------------------------------------------------------------------------|:---------------------------------------------------------|
| velocity selector | crossed $E$ and $B$; the forces cancel when $qE=qvB$                               | only $v=E/B$ passes straight                             |
| mass spectrometer | accelerate through $U$, then a half circle in $B$                                  | $r=\frac1B\sqrt{2mU/q}$, so $r\propto\sqrt m$            |
| cyclotron         | $T$ doesn't depend on $v$, so a fixed-frequency voltage keeps kicking the particle | $f=\dfrac{qB}{2\pi m}$, $K_{\max}=\dfrac{q^2B^2R^2}{2m}$ |
| Hall effect       | carriers drift sideways until an $E$ field balances $qvB$                          | $U_H=\dfrac{IB}{nqd}$; its sign shows the carriers' sign |

> [!example] Worked problem 9.5: separating isotopes
>
> *Ions $^{35}$Cl$^+$ and $^{37}$Cl$^+$ ($1\,\mathrm{u}=1.66\cdot10^{-27}\,\mathrm{kg}$) are accelerated through $1\,\mathrm{kV}$ and enter $B=0.5\,\mathrm{T}$. After a half circle they hit a plate. How far apart?*
>
> **Solve.** $r=\dfrac1B\sqrt{\dfrac{2mU}{e}}$ gives $5.39\,\mathrm{cm}$ and $5.54\,\mathrm{cm}$. They land at distances $2r$ from the entry slit, so they are $2\,\Delta r=\boxed{3\,\mathrm{mm}}$ apart.
>

## Forces on wires and loops

-   **A wire:** $F=BIl\sin\alpha$ (the sum of $qvB$ over its moving charges); direction by the same rule with $v$ replaced by $I$.

-   **Two parallel wires:** $F/l=\dfrac{\mu_0I_1I_2}{2\pi d}$; equal directions attract, opposite repel.

-   **A loop in a uniform field:** zero net force, but a torque $M=NIBS\sin\alpha$ ($\alpha$ between $B$ and the loop's normal). It turns the loop to face the field: the electric motor. For a coil of 100 turns, $4\times5\,\mathrm{cm}$, $0.5\,\mathrm{A}$ in $0.2\,\mathrm{T}$: $M_{\max}=NIBS=0.02\,\mathrm{N\,m}$.

> [!warning] Traps
>
> -   Electrons turn the opposite way to positive charges.
>
> -   Only the part of $v$ perpendicular to $B$ enters $r$.
>
> -   $B$ alone never changes a speed. If an answer has a magnetic field speeding something up, it is wrong.
>

> [!question] Practice (solutions at the end)
>
> 1.  A proton and an alpha particle (charge $2e$, mass $4m_p$) enter the same $B$. Compare their radii and periods (a) at equal speeds, (b) at equal kinetic energies.
>
> 2.  A $20\,\mathrm{cm}$ wire carrying $3\,\mathrm{A}$ lies at $30^\circ$ to $B=0.5\,\mathrm{T}$. Find the force on it.
>


---
[[08 Magnetic field of currents|← 08 Magnetic field of currents]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[10 Induction|10 Induction →]]

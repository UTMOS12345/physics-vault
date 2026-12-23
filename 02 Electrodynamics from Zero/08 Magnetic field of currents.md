---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Charges at rest make electric fields. Charges in motion, currents, also make a magnetic field $B$, whose lines are closed loops around the current. This chapter is the magnetic twin of Chapters 2 and 3: add up pieces (Biot–Savart) or use symmetry (Ampère). The new difficulty is drawing in 3D, so learn the notation first.
>

## Drawing 3D on paper

$\otimes$ means **into the page** (you see the tail of an arrow); $\odot$ means **out of the page** (you see its tip). Direction of $B$: **right-hand grip**, thumb along the current, curled fingers show how $B$ goes round.

![[ed08-fig1.png]]

## Biot–Savart: adding pieces

A tiny piece of wire $dl$ carrying $I$ gives, at distance $r$, 
$$
dB=\frac{\mu_0}{4\pi}\,\frac{I\,dl\,\sin\theta}{r^2},
$$
 where $\theta$ is the angle between the piece and the line to the point. It is Coulomb's law for currents, with an extra $\sin\theta$: a piece pointing straight at you gives nothing. Adding pieces of a straight segment with exactly the angle trick of the charged rod (Chapter 2) gives 
$$
B_{\rm segment}=\frac{\mu_0I}{4\pi r}\left(\cos\theta_1-\cos\theta_2\right),
$$
 with $\theta_1,\theta_2$ the angles between the wire and the lines to its two ends. An infinite wire has $\theta_1=0$, $\theta_2=\pi$: $B=\mu_0I/(2\pi r)$.

| Source                                            | Field                                    |
|:--------------------------------------------------|:-----------------------------------------|
| long straight wire, distance $r$                  | $B=\mu_0I/(2\pi r)$                      |
| half-infinite wire, at a point level with its end | $B=\mu_0I/(4\pi r)$                      |
| circular loop, at the centre                      | $B=\mu_0I/(2R)$                          |
| arc of angle $\varphi$, at its centre             | $B=\mu_0I\varphi/(4\pi R)$               |
| loop, on its axis at distance $x$                 | $B=\mu_0IR^2/\big(2(R^2+x^2)^{3/2}\big)$ |
| long solenoid, $n$ turns per metre                | $B=\mu_0nI$ inside, $0$ outside          |

Handy number: $\mu_0/(2\pi)=2\cdot10^{-7}\,\mathrm{T\,m/A}$.

## Ampère's law: the symmetry shortcut

$$
\oint\vec B\cdot d\vec l=\mu_0I_{\rm through}.
$$
 Go round a closed loop adding $B$ along it: the total is $\mu_0$ times the current passing through the loop. Like Gauss's law, it gives answers in one line when symmetry makes $B$ constant along the loop.

-   Circle round a wire: $B\cdot2\pi r=\mu_0I$.

-   Inside a thick wire (radius $R$, uniform current): the circle encloses $I\,r^2/R^2$, so $B=\dfrac{\mu_0Ir}{2\pi R^2}$, rising linearly to the surface.

-   Solenoid: a rectangle with one side inside gives $Bl=\mu_0nlI$.

> [!tip] What to draw
>
> Split any wire into straight pieces and arcs. For each piece, take its $B$ from the table and draw its direction at the point ($\otimes$ or $\odot$, by the right-hand grip). Then add with signs. Never add sizes before drawing directions.
>

> [!example] Worked problem 8.1: two parallel wires
>
> *Two long wires $10\,\mathrm{cm}$ apart each carry $5\,\mathrm{A}$. Find $B$ midway, for opposite and for equal current directions.*
>
> **Each wire alone.** at $5\,\mathrm{cm}$: $B=\dfrac{2\cdot10^{-7}\cdot5}{0.05}=2\cdot10^{-5}\,\mathrm{T}$.
>
> **Directions.** Draw the grip for each wire at the midpoint. Opposite currents: both fields point the same way (both $\otimes$, say): $\boxed{B=4\cdot 10^{-5}\,\mathrm{T}}$. Equal currents: opposite directions: $\boxed{B=0}$.
>
> **Force between them.** $F/l=\dfrac{\mu_0I_1I_2}{2\pi d}=5\cdot10^{-5}\,\mathrm{N/m}$; equal directions attract, opposite repel (Chapter 9).
>

> [!example] Worked problem 8.2: a square loop
>
> *A square loop of side $a=10\,\mathrm{cm}$ carries $5\,\mathrm{A}$. Find $B$ at its centre.*
>
> **One side.** A segment at distance $a/2$, whose ends are seen at $45^\circ$ and $135^\circ$: 
> $$
> B_{\rm side}=\frac{\mu_0I}{4\pi(a/2)}\left(\cos45^\circ-\cos135^\circ\right)=\frac{\sqrt2\,\mu_0I}{2\pi a}.
> $$
>
>
> **All sides.** By the grip rule all four point the same way at the centre: 
> $$
> B=4B_{\rm side}=\frac{2\sqrt2\,\mu_0I}{\pi a}=\boxed{5.7\cdot 10^{-5}\,\mathrm{T}}.
> $$
>
>
> **Check.** A circle of radius $5\,\mathrm{cm}$ gives $\mu_0I/(2R)=6.3\cdot10^{-5}\,\mathrm{T}$: close and slightly larger, since the circle's wire is on average nearer the centre.
>

> [!example] Worked problem 8.3: a hairpin
>
> *A long wire is bent into a hairpin: two parallel straight halves joined by a semicircle of radius $R$. Find $B$ at the semicircle's centre.*
>
> **Pieces.** The semicircle is half a loop: $\mu_0I/(4R)$. Each straight half is half-infinite and ends level with the centre: $\mu_0I/(4\pi R)$ each.
>
> **Directions.** Following the current round the hairpin, all three pieces circulate the same way about the centre, so they add: 
> $$
> B=\boxed{\frac{\mu_0I}{4R}\left(1+\frac 2\pi\right)}.
> $$
>
>

> [!example] Worked problem 8.4: a wire under a compass
>
> *A compass needle sits $5\,\mathrm{cm}$ above a long wire running north–south with $10\,\mathrm{A}$. The horizontal Earth field is $2\cdot10^{-5}\,\mathrm{T}$. How far does the needle turn?*
>
> **Solve.** $B_{\rm wire}=2\cdot10^{-7}\cdot10/0.05=4\cdot10^{-5}\,\mathrm{T}$, pointing east or west, perpendicular to Earth's field. The needle follows the total: $\tan\theta=B_{\rm wire}/B_{\rm Earth}=2$, so $\boxed{\theta\approx 63^\circ}$. This is Ørsted's 1820 discovery.
>

> [!warning] Traps
>
> -   Draw $\otimes$/$\odot$ for each source before adding: fields from different pieces can cancel.
>
> -   A wire segment pointing straight at the point contributes nothing ($\sin\theta=0$).
>
> -   Outside an ideal long solenoid $B=0$; inside a thick wire $B\propto r$.
>

> [!question] Practice (solutions at the end)
>
> 1.  A solenoid $50\,\mathrm{cm}$ long has $1000$ turns and carries $2\,\mathrm{A}$. Find $B$ inside. What current would give $10\,\mathrm{mT}$?
>
> 2.  A thick wire of radius $R$ carries current $I$ spread evenly. Where is $B$ strongest? Find $B$ at $r=R/2$ and at $r=2R$.
>


---
[[07 Current and circuits|← 07 Current and circuits]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[09 Magnetic forces|09 Magnetic forces →]]

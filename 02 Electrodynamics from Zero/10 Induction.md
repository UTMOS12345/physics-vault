---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Chapters 8–9: currents make $B$, and $B$ pushes on moving charges. Now the reverse: a *changing* magnetic flux drives a current. The induced current always fights the change that made it (Lenz). That one sentence decides every direction in this chapter, and energy conservation checks every answer.
>

## Faraday's law

$$
\Phi=BS\cos\alpha\ [\mathrm{Wb}=\mathrm{T\,m^2}],\qquad \mathcal E=-N\frac{d\Phi}{dt},\qquad q_{\rm passed}=\frac{N\,\Delta\Phi}{R}.
$$
 Three ways to change the flux:

| What changes                      | Name            | EMF                                |
|:----------------------------------|:----------------|:-----------------------------------|
| $B$ changes in time               | transformer EMF | $\mathcal E=S\,dB/dt$              |
| the area changes (a rod slides)   | motional EMF    | $\mathcal E=Blv$                   |
| the angle changes (a frame spins) | generator       | $\mathcal E=NBS\omega\sin\omega t$ |

Motional EMF is really the Lorentz force: free electrons in a moving rod feel $evB$ and are pushed along it. Faraday's law covers both cases with one formula.

## Lenz's rule in four steps

> [!tip] What to draw
>
> ![[ed10-fig1.png]]
>
> 1.  **What changes?** The flux $\otimes$ through the loop grows as it falls in.
>
> 2.  **What does the loop want?** To fight the growth: it makes $\odot$ inside itself.
>
> 3.  **Which current gives $\odot$ inside?** Right-hand grip: counterclockwise.
>
> 4.  **The force:** on the bottom edge (the only edge in the field) $F=BIL$ points up, against the motion.
>
> The induced force always opposes the motion that caused it; otherwise energy would come from nothing.
>

> [!example] Worked problem 10.1: a falling loop reaches a steady speed
>
> *A square loop (side $L=10\,\mathrm{cm}$, mass $10\,\mathrm{g}$, resistance $0.1\,\mathrm{\Omega}$) falls, bottom edge first, into a horizontal field $B=0.5\,\mathrm{T}$. Find its steady speed while it enters.*
>
> **Chain.** EMF of the bottom edge $\mathcal E=BLv$ $\to$ current $I=BLv/R$ $\to$ braking force $F=BIL=B^2L^2v/R$ $\to$ steady when $F=mg$.
>
> **Solve.** 
> $$
> mg=\frac{B^2L^2v}{R}\ \Rightarrow\ v=\frac{mgR}{B^2L^2}=\frac{0.01\cdot9.81\cdot0.1}{0.25\cdot0.01}=\boxed{3.9\,\mathrm{m/s}}.
> $$
>
>
> **Checks.** A larger $R$ means a weaker current and weaker braking, so a faster fall: correct direction. Once the loop is *completely* inside, the flux stops changing, the current and the braking vanish, and it speeds up under gravity again.
>

> [!example] Worked problem 10.2: a rod on rails, with an energy check
>
> *A $20\,\mathrm{cm}$ rod slides at a steady $3\,\mathrm{m/s}$ along rails closed through $2\,\mathrm{\Omega}$, in $B=0.4\,\mathrm{T}$. Find the current and the force needed to keep the speed.*
>
> **Solve.** $\mathcal E=Blv=0.24\,\mathrm{V}$, $I=\mathcal E/R=\boxed{0.12\,\mathrm{A}}$, braking $F=BIl=\boxed{9.6\,\mathrm{mN}}$, so you must push with $9.6\,\mathrm{mN}$.
>
> **Energy check (always do it).** Your power $Fv=28.8\,\mathrm{mW}$; heat $I^2R=28.8\,\mathrm{mW}$. They match.
>
> **General.** The drag is $kv$ with $k=B^2l^2/R$; with a constant applied force the terminal speed is $v=FR/(B^2l^2)$. A capacitor across the rails adds a "virtual mass" $CB^2l^2$; an inductor makes the rod oscillate with $\omega=Bl/\sqrt{mL}$.
>

> [!example] Worked problem 10.3: charge through a flipped coil
>
> *A coil of 100 turns and area $10\,\mathrm{cm^2}$ (resistance $5\,\mathrm{\Omega}$) lies perpendicular to $B=0.05\,\mathrm{T}$ and is turned over. What charge passes?*
>
> **Solve.** The flux goes from $+BS$ to $-BS$: $\Delta\Phi=2BS$. Then $q=\dfrac{N\cdot2BS}{R}=\dfrac{100\cdot2\cdot0.05\cdot10^{-3}}{5}=\boxed{2\,\mathrm{mC}}$, however fast it is turned. (That is how a ballistic galvanometer measures fields.)
>

## The induced electric field

A changing $B$ creates an electric field even in empty space, with **closed** field lines. For a long solenoid of radius $R$, symmetry makes $E$ the same all round a circle of radius $r$, so $\oint E\,dl=E\cdot2\pi r$: 
$$
E\cdot2\pi r=\pi r^2\frac{dB}{dt}\ \Rightarrow\ E=\frac r2\frac{dB}{dt}\ (r<R),\qquad E=\frac{R^2}{2r}\frac{dB}{dt}\ (r>R).
$$
 $E$ exists *outside* the solenoid, where $B=0$: only the flux inside matters. Because the lines close, the work around a loop is *not* zero; "work round a closed path is zero" holds only for fields made by charges. Example: $n=1000$ turns/m, $R=2\,\mathrm{cm}$, current rising at $5\,\mathrm{A/s}$: $dB/dt=\mu_0n\,dI/dt=6.3\,\mathrm{mT/s}$, and $E=3.1\cdot10^{-5}\,\mathrm{V/m}$ both at $1\,\mathrm{cm}$ and at $4\,\mathrm{cm}$.

## Inductors: inertia for current

$$
\mathcal E_{si}=-L\frac{dI}{dt},\qquad W=\frac{LI^2}{2},\qquad L_{\rm solenoid}=\mu_0n^2V,\qquad \tau_{RL}=\frac LR,\qquad \omega_{LC}=\frac{1}{\sqrt{LC}}.
$$
 An inductor resists changes in current as mass resists changes in velocity: $L\leftrightarrow m$, $I\leftrightarrow v$, $\tfrac12LI^2\leftrightarrow\tfrac12mv^2$.

> [!example] Worked problem 10.4: RL and LC
>
> *(a) $L=0.5\,\mathrm{H}$, $R=10\,\mathrm{\Omega}$, $\mathcal E=12\,\mathrm{V}$ switched on. (b) $C=10\,\mathrm{\mu F}$ charged to $q_0$ is connected to $L=0.1\,\mathrm{H}$.*
>
> **(a).** $I=\dfrac{\mathcal E}{R}\left(1-e^{-t/\tau}\right)$ with $\tau=L/R=\boxed{0.05\,\mathrm{s}}$, rising to $1.2\,\mathrm{A}$ and storing $\tfrac12LI^2=\boxed{0.36\,\mathrm{J}}$.
>
> **(b).** Energy sloshes between $C$ and $L$ like a spring and mass: $\omega=1/\sqrt{LC}=\boxed{1000\,\mathrm{rad/s}}$, $f\approx159\,\mathrm{Hz}$, maximum current $\omega q_0$ (from $\tfrac{q_0^2}{2C}=\tfrac12LI_{\max}^2$).
>

> [!warning] Traps
>
> -   Lenz opposes the *change* in flux, not the flux itself.
>
> -   A loop moving inside a uniform field has no EMF: the flux isn't changing.
>
> -   Always check that the mechanical power put in equals the heat produced.
>

> [!question] Practice (solutions at the end)
>
> 1.  A frame of 50 turns and area $0.02\,\mathrm{m^2}$ spins at $50$ revolutions per second in $B=0.2\,\mathrm{T}$. Find the maximum EMF.
>
> 2.  A rod of mass $m$ slides without friction down rails inclined at $\theta$, a distance $l$ apart and closed by $R$, in a *vertical* field $B$. Find its terminal speed.
>


---
[[09 Magnetic forces|← 09 Magnetic forces]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[11 Maxwell's equations|11 Maxwell's equations →]]
